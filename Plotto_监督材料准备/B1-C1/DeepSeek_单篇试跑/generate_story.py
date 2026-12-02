import argparse
import hashlib
import http.client
import json
import string
from collections import Counter
from itertools import groupby
from pathlib import Path

from generate_outline import (
    DEFAULT_OUTPUT_DIR, HERE, MODEL, REASONING_EFFORT, array_schema, build_b_stages, expand_masterplot_b,
    load_api_key, object_schema, render_prompt, request_deepseek,
)


OUTLINE_FILE = HERE / "R1512_大纲.json"
ABC_EVIDENCE_TYPES = ["direct", "contextual"]
WRITING_DEFAULTS = {
    "style": "清楚自然的中文中短篇小说。叙述口吻符合主角的身份和处境。",
    "point_of_view": "第一人称限知。由主角用「我」讲述亲历的事。",
    "detail_rules": "关键选择、发现和后果写成具体场景。过渡随情节需要简写。",
}
SETTINGS = {
    "model": MODEL,
    "reasoning": {"effort": REASONING_EFFORT},
    "temperature": 0.7,
    "max_output_tokens": 32768,
    "stream": False,
}


def build_prompt(row_number, chain, outline, writing_settings):
    masterplot = {
        key: {field: clause[field] for field in ("clause", "label")}
        for key, clause in outline["masterplot"].items()
    }
    masterplot["B"]["stages"] = build_b_stages(chain)
    prompt_outline = {
        **outline,
        "masterplot": masterplot,
        "paragraphs": [
            {field: value for field, value in paragraph.items() if field != "basis"}
            for paragraph in outline["paragraphs"]
        ],
    }
    outline_json = json.dumps({"row_number": row_number, "chain": chain, "outline": prompt_outline},
                              ensure_ascii=False, separators=(",", ":"))
    return render_prompt("正文提示词模板.md", outline_json=outline_json, **writing_settings)


def build_payload(prompt, outline, model=MODEL):
    text = {"type": "string"}
    symbols = [symbol for person in outline["characters"] for symbol in person["symbols"]]
    labels = [f"{key}{clause['clause']}" for key, clause in outline["masterplot"].items()]
    annotation = object_schema(
        outline_paragraph_id={"type": "string", "enum": [p["paragraph_id"] for p in outline["paragraphs"]]},
        text=text,
        abc_evidence=array_schema(object_schema(
            label={"type": "string", "enum": labels},
            quote=text,
            evidence_type={"type": "string", "enum": ABC_EVIDENCE_TYPES},
        )),
        mentions=array_schema(object_schema(symbol={"type": "string", "enum": symbols}, text=text)),
    )
    return {**SETTINGS, "model": model,
            "instructions": "写一篇读者可以直接阅读的中文短篇。写作设置决定叙述口吻，大纲约束事件、因果和结局。",
            "input": prompt, "text": {"format": {
        "type": "json_schema", "name": "plotto_story",
        "schema": object_schema(paragraphs=array_schema(annotation)),
    }}}


def tag_paragraphs(output, outline):
    planned = {p["paragraph_id"]: p for p in outline["paragraphs"]}
    expected_order = list(planned)
    planned_abc = {label: {p["P"]} for p in planned.values() for label in p["abc"]}
    b_label = f"B{outline['masterplot']['B']['clause']}"
    planned_abc[b_label] = {p["P"] for p in planned.values()}
    symbols = {s for person in outline["characters"] for s in person["symbols"]}

    raw_paragraphs = output["paragraphs"]
    found_order = [p["outline_paragraph_id"] for p in raw_paragraphs]
    if (set(found_order) != set(expected_order)
            or found_order != sorted(found_order, key=expected_order.index)):
        raise ValueError("正文的大纲段号缺失、未知或顺序有误")

    totals = Counter(found_order)
    parts = Counter()
    seen_direct_abc = set()
    paragraphs = []
    for p in raw_paragraphs:
        parent_id = p["outline_paragraph_id"]
        anchor = planned[parent_id]
        text = p["text"].strip()
        if not text or "\n" in text or text == anchor["text"].strip():
            raise ValueError(f"{parent_id} 的正文为空、包含多段或逐字照抄了大纲")

        abc = []
        for entry in p["abc_evidence"]:
            label, quote = entry["label"], entry["quote"]
            evidence_type = entry.get("evidence_type")
            if anchor["P"] not in planned_abc.get(label, ()):
                raise ValueError(f"{parent_id} 的 {label} 证据所在 P 不匹配")
            if not quote.strip() or quote not in text:
                raise ValueError(f"{parent_id} 的 {label} 证据引文未逐字出现在本段正文")
            if evidence_type not in ABC_EVIDENCE_TYPES:
                raise ValueError(f"{parent_id} 的 {label} 缺少有效的证据类型")
            if evidence_type == "direct" and label not in abc:
                abc.append(label)
        for entry in p["mentions"]:
            ref = entry["text"]
            if entry["symbol"] not in symbols or not ref.strip() or ref not in text:
                raise ValueError(f"{parent_id} 的人物指代无效")
        seen_direct_abc.update(abc)

        index = parts[parent_id]
        if totals[parent_id] == 1:
            paragraph_id = parent_id
        else:
            suffix = string.ascii_lowercase[index] if index < 26 else f"-{index + 1}"
            paragraph_id = parent_id + suffix
        parts[parent_id] += 1
        paragraphs.append({**p, "text": text, "paragraph_id": paragraph_id, "P": anchor["P"],
                           "abc": abc, "function": anchor["function"], "basis": anchor["basis"]})
    missing_direct_abc = set(planned_abc) - seen_direct_abc
    if missing_direct_abc:
        raise ValueError(f"正文缺少直接证据：{', '.join(sorted(missing_direct_abc))}")
    return paragraphs


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def save_story(stem, row_number, chain, outline, output, generation):
    outline_sequence = [paragraph["P"] for paragraph in outline["paragraphs"]]
    legacy_sequence = [pid for pid, _ in groupby(outline_sequence)]
    if chain != outline_sequence and chain != legacy_sequence:
        raise ValueError("大纲段落的 P 顺序与输入情节链不一致")
    paragraphs = tag_paragraphs(output, outline)
    machine, reading = stem.with_suffix(".json"), stem.with_suffix(".txt")
    masterplot = expand_masterplot_b(outline["masterplot"], chain, outline["paragraphs"])
    write_json(machine, {"row_number": row_number, "title": outline["title"], "chain": chain,
                         "masterplot": masterplot, "characters": outline["characters"],
                         "paragraphs": paragraphs, "generation": generation})
    reading.write_text("\n\n".join(p["text"] for p in paragraphs) + "\n", encoding="utf-8")
    return machine, reading


def main():
    parser = argparse.ArgumentParser(description="根据现有 Plotto 大纲生成故事正文")
    parser.add_argument("--model", choices=(MODEL, "deepseek-v4-pro"), default=MODEL)
    parser.add_argument("--outline", type=Path, default=OUTLINE_FILE, help="已审阅的单篇大纲 JSON")
    parser.add_argument("--style", default=WRITING_DEFAULTS["style"], help="正文文风")
    parser.add_argument("--point-of-view", default=WRITING_DEFAULTS["point_of_view"], help="人称与视角")
    parser.add_argument("--detail-rules", default=WRITING_DEFAULTS["detail_rules"], help="细节展开要求")
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR, help="本版本的输出目录")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prepare", action="store_true", help="只填充提示词和请求配置")
    mode.add_argument("--model-output", type=Path, help="读取已有的模型段落 JSON 并导出正文")
    args = parser.parse_args()
    try:
        raw = args.outline.read_bytes()
        data = json.loads(raw)
        record, = data["records"]
        outline = record["outline"]
        row_number, chain = record["row_number"], data["chain"]
        stem = args.output_dir / f"R{row_number}_正文"
        if stem.with_suffix(".json").exists() or stem.with_suffix(".txt").exists():
            raise ValueError("此目录已有故事正文，请为新版本指定另一个 --output-dir")
        args.output_dir.mkdir(parents=True, exist_ok=True)
        if args.model_output is not None:
            output = json.loads(args.model_output.read_text(encoding="utf-8"))
            generation = {"source_file": str(args.model_output.resolve())}
        else:
            writing_settings = {key: getattr(args, key) for key in WRITING_DEFAULTS}
            prompt = build_prompt(row_number, chain, outline, writing_settings)
            payload = build_payload(prompt, outline, args.model)
            prompt_file = stem.with_name(stem.name + "提示词.txt")
            config_file = stem.with_name(stem.name + "配置.json")
            config = {"endpoint": "https://api.deepseek.com/responses", "method": "POST",
                      "request": {k: v for k, v in payload.items() if k != "input"},
                      "prompt_file": prompt_file.name, "outline_file": str(args.outline.resolve()),
                      "writing_settings": writing_settings,
                      "outline_sha256": hashlib.sha256(raw).hexdigest()}
            prompt_file.write_text(prompt, encoding="utf-8")
            write_json(config_file, config)
            print(prompt_file, flush=True)
            print(config_file, flush=True)
            if args.prepare:
                return

            output, generation = request_deepseek(payload, load_api_key())
            write_json(config_file, {**config, "response": generation})
        try:
            saved_files = save_story(stem, row_number, chain, outline, output, generation)
        except (ValueError, KeyError, TypeError, AttributeError) as exc:
            review = stem.with_name(stem.name + "_待校验.json")
            write_json(review, output)
            raise ValueError(f"{exc}。已保存模型原始 JSON 供核对：{review.name}") from exc

        for saved in saved_files:
            print(saved)
    except (ValueError, KeyError, TypeError, OSError, http.client.HTTPException) as exc:
        raise SystemExit(str(exc)) from exc


if __name__ == "__main__":
    main()
