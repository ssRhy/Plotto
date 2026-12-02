import argparse
from concurrent.futures import ThreadPoolExecutor
from itertools import groupby
import json
from pathlib import Path
import re
import sys
import time

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1]
ORIGINAL = DATA.parent / "Plotto" / "plotto.txt"
sys.path.insert(0, str(DATA / "B1-C1" / "DeepSeek_单篇试跑"))

from generate_outline import (  # noqa: E402
    MODEL, array_schema, load_api_key, object_schema, request_deepseek,
)

GENRES = {
    "古代": "古代社会，权利义务、身份、行业与技术遵循具体时代的条件。",
    "现代": "现代社会，以可辨认的当代制度、职业和日常物件推动事件。",
    "科幻": "有明确科技或社会条件的未来。设定须实际参与事件的因果，人物选择仍是主线。",
}
SETTINGS = {
    "model": MODEL, "reasoning": {"effort": "none"}, "temperature": 0.7,
    "max_output_tokens": 8192, "stream": False,
}
STRING = {"type": "string"}
PASSAGE = object_schema(label=STRING, quote=STRING)


def json_read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def json_write(path, value):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def json_lines(path):
    with path.open(encoding="utf-8") as source:
        for line in source:
            yield json.loads(line)


def prepare():
    groups = json_read(HERE / "选链.json")
    rows = {int(row) for group in groups for row in group["routes"]}
    clauses_text = ORIGINAL.read_text(encoding="utf-8")
    clauses = {}
    for axis in "ABC":
        section = clauses_text.split(f"-- ID:{axis.lower()}-clauses\n", 1)[1]
        clauses[axis] = {
            number or numbered: line.strip(" ,") for number, numbered, line in
            re.findall(r"^(?:\((\d+)\)|(\d+)\.) (.+)$", section.split("-- FORMAT:subtitle", 1)[0], re.M)
        }
    sources = {}
    for route in json_lines(DATA / "第二批" / "routes.jsonl"):
        if route["original_reference"] and route["engine_exact_text"]:
            for row in rows.intersection(route["strict_row_numbers"]):
                if row in sources:
                    raise ValueError(f"R{row} 有多个原书来源")
                sources[row] = route
    assert len(groups) == 12 and len({tuple(g["abc"]) for g in groups}) == 12 and len(rows) == 36
    assert len(sources) == 36 and len({tuple(r["P"]) for r in sources.values()}) == 36
    blueprints = {}
    for group in groups:
        a, b, c = group["abc"]
        assert len(group["routes"]) == 3
        for row, notes in group["routes"].items():
            route = sources[int(row)]
            assert route["B"] == b and c in route["C"] and len(route["stages"]) == 3, row
            blueprints[row] = {
                "source_row": int(row), "route_id": route["id"], "P": route["P"],
                "ABC": {f"{k}{n}": clauses[k][str(n)] for k, n in zip("ABC", (a, b, c), strict=True)},
                "source_stages": [{key: s[key] for key in ("P", "position", "source", "en")}
                                  for s in route["stages"]],
                "adaptation_notes": notes,
            }
    json_write(HERE / "共用结构底稿.json", blueprints)
    jobs = [{"id": f"R{row}_{genre}", "source_row": int(row), "genre": genre}
            for row in blueprints for genre in GENRES]
    assert len(jobs) == 108
    json_write(HERE / "任务清单.json", jobs)


def payload(job, blueprint, previous_error):
    genre = job["genre"]
    labels = list(blueprint["ABC"])
    paragraph = object_schema(
        P={"type": "string", "enum": blueprint["P"]}, text=STRING,
        abc_evidence=array_schema(object_schema(label={"type": "string", "enum": labels}, quote=STRING)),
        mentions=array_schema(object_schema(symbol=STRING, text=STRING)),
    )
    schema = object_schema(
        title=STRING,
        characters=array_schema(object_schema(symbol=STRING, name=STRING, role=STRING)),
        paragraphs=array_schema(paragraph),
    )
    prompt = (
        "按下列共用结构底稿直接写一篇完整、自然的中文短篇小说。第三人称，以主人公为中心。"
        "用场景呈现关键行动、选择和后果，过渡随叙事需要简写，随情节需要自然展开篇幅。"
        "为三个 P 原书片段依次安排实际发生的事件，每个 P 可含多个自然段。"
        "改编注记用于选择原文备选、交代因果、明确目标 ABC。配合题材的人名、地点、具体职业、媒介可以变化。"
        "保持人物关系、事件顺序、错误判断、行为机制和终局性质。全文收束于目标 C。"
        "角色以原书代号锚定，使用多个真实角色时给各自唯一码。"
        "ABC 证据仅引用所在自然段中的确切连续原文，A/B/C 各至少给一处直接证据。"
        "mentions 为所在段真实涉及角色的指代表达，同样逐字引用。"
        "所有 JSON 字段齐全，单个 text 为一个自然段。"
        f"\n题材：{genre}。{GENRES[genre]}\n共用结构底稿：\n"
        + json.dumps(blueprint, ensure_ascii=False)
    )
    if previous_error:
        prompt += f"\n上次输出的程序校验反馈：{previous_error}"
    return {**SETTINGS, "instructions": "写作并标注一篇完整中文小说。返回所指定的 JSON。",
            "input": prompt, "text": {"format": {"type": "json_schema", "name": "pilot_story", "schema": schema}}}


def validate(story, blueprint):
    if not story["title"].strip() or not story["characters"] or not story["paragraphs"]:
        raise ValueError("缺标题、人物或正文")
    symbols = [c["symbol"] for c in story["characters"]]
    if len(symbols) != len(set(symbols)) or "A" not in symbols:
        raise ValueError("人物代号重复或缺主人公 A")
    if any(not all(c[k].strip() for k in ("name", "role", "symbol")) for c in story["characters"]):
        raise ValueError("人物字段为空")
    if [p for p, _ in groupby(d["P"] for d in story["paragraphs"])] != blueprint["P"]:
        raise ValueError("P 段落覆盖或顺序不一致")
    found = set()
    for i, paragraph in enumerate(story["paragraphs"], 1):
        body = paragraph["text"].strip()
        if not body or "\n" in body:
            raise ValueError(f"段{i}不是单个非空自然段")
        paragraph["paragraph_id"] = f"D{i:02d}"
        for evidence in paragraph["abc_evidence"]:
            if evidence["label"] not in blueprint["ABC"] or not evidence["quote"].strip() or evidence["quote"] not in body:
                raise ValueError(f"段{i}的 ABC 引文不匹配")
            found.add(evidence["label"])
        for mention in paragraph["mentions"]:
            if mention["symbol"] not in symbols or not mention["text"].strip() or mention["text"] not in body:
                raise ValueError(f"段{i}的指代引文不匹配")
    if found != set(blueprint["ABC"]):
        raise ValueError(f"缺少 ABC 证据：{', '.join(sorted(set(blueprint['ABC']) - found))}")


def generate(job, blueprint, credential):
    folder = HERE / "生成" / job["id"]
    folder.mkdir(parents=True, exist_ok=True)
    official = folder / "正文.json"
    reading = folder / "正文.txt"
    if official.exists():
        if not reading.exists():
            write_reading(reading, json_read(official))
        return job["id"], "已完成"
    prior = sorted(folder.glob("尝试*/状态.json"))
    last_error = json_read(prior[-1]).get("error", "") if prior else ""
    for index in range(len(prior) + 1, 4):
        attempt = folder / f"尝试{index}"
        attempt.mkdir(exist_ok=True)
        if (attempt / "模型响应.json").exists():
            receipt = json_read(attempt / "模型响应.json")
            raise RuntimeError(f"{job['id']} 已有响应 {receipt.get('id', '')}，请核对该次状态")
        request = payload(job, blueprint, last_error)
        json_write(attempt / "请求.json", request)
        start = time.monotonic()
        meta = {}
        try:
            story, meta = request_deepseek(
                request, credential, record_response=lambda result: json_write(attempt / "模型响应.json", result),
            )
            validate(story, blueprint)
            body = "".join(x["text"] for x in story["paragraphs"])
            story.update(job=job, P=blueprint["P"], ABC=blueprint["ABC"], generation=meta,
                         hanzi=len(re.findall(r"[\u3400-\u9fff]", body)))
            json_write(official, story)
            write_reading(reading, story)
            json_write(attempt / "状态.json", {"status": "structural_pass", "seconds": round(time.monotonic()-start, 2)})
            return job["id"], "程序校验通过"
        except (ValueError, KeyError, TypeError, OSError) as error:
            last_error = str(error)
            json_write(attempt / "状态.json", {"status": "failed", "error": last_error,
                       "seconds": round(time.monotonic()-start, 2)})
            if any(f"HTTP {s}" in last_error for s in (400, 401, 402, 403, 404)):
                raise RuntimeError(last_error) from error
            if index < 3:
                time.sleep(2 ** index)
    return job["id"], f"生成失败：{last_error}"


def write_reading(path, story):
    path.write_text(story["title"] + "\n\n" + "\n\n".join(p["text"] for p in story["paragraphs"]) + "\n",
                    encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("prepare", "generate"))
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()
    if args.mode == "prepare":
        prepare()
        return
    credential = load_api_key()
    blueprints = json_read(HERE / "共用结构底稿.json")
    jobs = json_read(HERE / "任务清单.json")

    def process(job):
        task, status = generate(job, blueprints[str(job["source_row"])], credential)
        print(task, status, flush=True)

    process(jobs[0])
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        list(executor.map(process, jobs[1:]))


if __name__ == "__main__":
    main()
