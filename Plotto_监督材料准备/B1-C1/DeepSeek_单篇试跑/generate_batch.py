"""Generate one outlined story per Plotto row in a JSONL manifest."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import fcntl
import json
from pathlib import Path
import subprocess
import sys

from generate_outline import HERE, load_api_key


DEFAULT_MANIFEST = HERE.parent / "正式批次" / "六组100条_生成清单.jsonl"


def json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def read_manifest(path):
    specs = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        spec = json.loads(line)
        row = spec["row_number"]
        if type(row) is not int or row < 1 or row in specs:
            raise ValueError(f"清单记录号无效或重复：{row}")
        for key in "ABC":
            clause = spec["target_abc"][key]["clause"]
            if type(clause) is not int or clause < 1:
                raise ValueError(f"R{row} 的 {key} 条款编号无效")
        specs[row] = spec
    if not specs:
        raise ValueError("清单为空")
    return specs


def abc_name(spec):
    return "-".join(f"{key}{spec['target_abc'][key]['clause']}" for key in "ABC")


def run_step(script, flag, input_file, folder, log):
    result = subprocess.run(
        [sys.executable, "-B", str(HERE / script), flag, str(input_file),
         "--output-dir", str(folder)],
        text=True, capture_output=True,
    )
    with log.open("a", encoding="utf-8") as stream:
        stream.write(f"\n{script} · 退出码 {result.returncode}\n{result.stdout}{result.stderr}")
    return result


def generate(spec, output_dir):
    row = spec["row_number"]
    group = abc_name(spec)
    folder = output_dir / group / f"R{row}"
    result = {"row_number": row, "ABC": group, "folder": str(folder.relative_to(output_dir))}
    source = folder / f"R{row}_大纲输入.json"
    log = folder / "执行记录.txt"
    outline = folder / f"R{row}_大纲.json"
    story = folder / f"R{row}_正文.json"
    draft = folder / f"R{row}_正文_待校验.json"
    try:
        folder.mkdir(parents=True, exist_ok=True)
        if source.exists():
            if json.loads(source.read_text(encoding="utf-8")) != spec:
                raise ValueError("此输出目录的输入与清单不同，请指定新目录")
        else:
            source.write_text(json_text(spec), encoding="utf-8")

        if not outline.exists():
            step = run_step("generate_outline.py", "--spec", source, folder, log)
            if step.returncode:
                return {**result, "status": "大纲失败", "error": step.stderr.strip()}

        if not story.exists() and not draft.exists():
            step = run_step("generate_story.py", "--outline", outline, folder, log)
            if step.returncode and not draft.exists():
                return {**result, "status": "正文失败", "error": step.stderr.strip()}

        if story.exists():
            return {**result, "status": "已导出"}

        reading = folder / f"R{row}_正文_原稿阅读版.txt"
        if not reading.exists():
            paragraphs = json.loads(draft.read_text(encoding="utf-8"))["paragraphs"]
            reading.write_text("\n\n".join(p["text"] for p in paragraphs) + "\n", encoding="utf-8")
        return {**result, "status": "保留原稿"}
    except (ValueError, OSError, KeyError, TypeError) as error:
        return {**result, "status": "本地失败", "error": str(error)}


def main():
    parser = argparse.ArgumentParser(description="批量运行 Plotto → DeepSeek 大纲 → 正文和逐段证据")
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST, help="每行一个大纲输入 JSON")
    parser.add_argument("--rows", nargs="+", type=int, help="只生成指定的对照页记录号")
    parser.add_argument("--out", type=Path, help="输出目录。使用同一目录可接着跑")
    parser.add_argument("--jobs", type=int, default=4, help="并行的故事数，默认 4")
    parser.add_argument("--run", action="store_true", help="实际调用 API。默认仅显示任务数")
    args = parser.parse_args()
    try:
        specs = read_manifest(args.manifest)
        chosen = {row: specs[row] for row in dict.fromkeys(args.rows)} if args.rows else specs
        counts = Counter(map(abc_name, chosen.values()))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(f"读取清单或记录号失败：{error}")
    if args.jobs < 1 or (args.run and args.out is None):
        parser.error("--jobs 至少为 1，实际生成须给出 --out")
    for group, count in counts.items():
        print(f"{group}  {count} 条")
    print(f"合计 {len(chosen)} 条，全部为新任务时需 {2 * len(chosen)} 次 API 调用。", flush=True)
    if not args.run:
        return 0

    try:
        load_api_key()
        output_dir = args.out.resolve()
        output_dir.mkdir(parents=True, exist_ok=True)
        with (output_dir / ".batch.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            with ThreadPoolExecutor(max_workers=args.jobs) as pool:
                jobs = [pool.submit(generate, spec, output_dir) for spec in chosen.values()]
                results = []
                for job in as_completed(jobs):
                    item = job.result()
                    results.append(item)
                    print(f"R{item['row_number']}  {item['status']}", flush=True)
            report = output_dir / "批次结果.json"
            previous = json.loads(report.read_text(encoding="utf-8")) if report.exists() else []
            by_task = {(item["ABC"], item["row_number"]): item for item in [*previous, *results]}
            temporary = report.with_suffix(".tmp")
            temporary.write_text(json_text([by_task[key] for key in sorted(by_task)]), encoding="utf-8")
            temporary.replace(report)
    except BlockingIOError:
        parser.error("已有批次正在使用该输出目录")
    except (OSError, ValueError) as error:
        parser.error(str(error))

    print(report)
    return int(any(item["status"] not in {"已导出", "保留原稿"} for item in results))


if __name__ == "__main__":
    raise SystemExit(main())
