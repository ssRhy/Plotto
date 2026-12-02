import argparse
import http.client
import json
import os
import re
import ssl
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = Path(__file__).resolve().parents[3] / "sites/plotto-bilingual/dist/plotto-bilingual.jsonl"
MODEL = "deepseek-flash"
REASONING_EFFORT = "high"
DEFAULT_SPEC = HERE / "R1512_大纲输入.json"
DEFAULT_OUTPUT_DIR = HERE / "模板试跑"


def check_strings(obj, fields):
    if not isinstance(obj, dict) or any(
        not isinstance(obj.get(field), str) or not obj[field].strip() for field in fields
    ):
        raise ValueError(f"字段不能为空，需检查 {', '.join(fields)}")


def abc_labels(spec):
    return [f"{key}{spec['target_abc'][key]['clause']}" for key in "ABC"]


def load_spec(path):
    spec = json.loads(path.read_text(encoding="utf-8"))
    if type(spec["row_number"]) is not int or spec["row_number"] < 1:
        raise ValueError("row_number 应是对照页的正整数记录号")
    target_abc = spec["target_abc"]
    if not isinstance(target_abc, dict) or set(target_abc) != set("ABC"):
        raise ValueError("target_abc 需要提供 A、B、C 三项")
    for clause in target_abc.values():
        check_strings(clause, ("label",))
        if type(clause["clause"]) is not int or clause["clause"] < 1:
            raise ValueError("ABC 条款号应为正整数")
    for key in ("adaptation_constraints", "basis_labels"):
        values = spec[key]
        if not isinstance(values, list) or any(not isinstance(x, str) or not x.strip() for x in values):
            raise ValueError(f"{key} 应为文本数组")
    if not spec["basis_labels"]:
        raise ValueError("至少指定一种依据标签")
    if not isinstance(spec["role_bindings"], list) or not spec["role_bindings"]:
        raise ValueError("role_bindings 需要列出本篇角色")
    for role in spec["role_bindings"]:
        check_strings(role, ("symbol", "role"))
        if "name" in role:
            check_strings(role, ("name",))
    if len({role["symbol"] for role in spec["role_bindings"]}) != len(spec["role_bindings"]):
        raise ValueError("role_bindings 的角色代号须唯一")
    return spec


def load_route(row_number, target_abc):
    with SOURCE.open(encoding="utf-8") as source:
        for line in source:
            item = json.loads(line)
            for record in item["records"]:
                if record["row_number"] == row_number:
                    chain = item["chain"]
                    if (record["B"] != target_abc["B"]["clause"]
                            or target_abc["C"]["clause"] not in record["C"]
                            or [stage["P"] for stage in record["stages"]] != chain):
                        raise ValueError(f"对照页 R{row_number} 的情节链或 B/C 与输入不符")
                    return chain, record
    raise ValueError(f"对照页 JSONL 未找到 R{row_number}")


def render_prompt(template, **values):
    return re.sub(r"\{\{([a-z_]+)\}\}", lambda match: values[match[1]],
                  (HERE / template).read_text(encoding="utf-8"))


def build_b_stages(chain):
    if len(chain) == 3:
        roles = ("前置情节", "核心情节", "后续情节")
        return [{"P": pid, "role": role} for pid, role in zip(chain, roles, strict=True)]
    return [{"P": pid} for pid in chain]


def outline_slots(chain):
    return {f"D{index:02}": pid for index, pid in enumerate(chain, 1)}


def expand_masterplot_b(masterplot, chain, paragraphs):
    return {**masterplot, "B": {
        **masterplot["B"],
        "stages": build_b_stages(chain),
        "summary": "\n\n".join(paragraph["text"] for paragraph in paragraphs),
    }}


def build_prompt(chain, record, spec):
    clause_roles = ("主人公属性与初始处境", "全局主冲突及其具体发展", "最终结果及代价")
    masterplot = {
        key: {**spec["target_abc"][key], "tag": label, "role": role}
        for key, label, role in zip("ABC", abc_labels(spec), clause_roles, strict=True)
    }
    masterplot["B"]["stages"] = [
        {**stage, **position, "outline_key": slot}
        for stage, position, slot in zip(record["stages"], build_b_stages(chain),
                                         outline_slots(chain), strict=True)
    ]
    return render_prompt(
        "大纲提示词模板.md",
        masterplot_json=json.dumps({"row_number": record["row_number"], "masterplot": masterplot},
                                   ensure_ascii=False, indent=2),
        adaptation_constraints=json.dumps({"requirements": spec["adaptation_constraints"],
                                            "role_bindings": spec["role_bindings"]}, ensure_ascii=False),
        basis_labels=json.dumps(spec["basis_labels"], ensure_ascii=False),
    )


def object_schema(**properties):
    return {"type": "object", "properties": properties,
            "required": list(properties), "additionalProperties": False}


def array_schema(items):
    return {"type": "array", "items": items}


def request_outline(prompt, chain, spec, api_key):
    string = {"type": "string"}
    character = object_schema(symbol={"type": "string", "enum": [c["symbol"] for c in spec["role_bindings"]]},
                              name=string, role=string)
    paragraph = object_schema(function=string, text=string,
                              basis=array_schema({"type": "string", "enum": spec["basis_labels"]}),
                              abc=array_schema({"type": "string", "enum": abc_labels(spec)}))
    slots = outline_slots(chain)
    schema = object_schema(title=string, characters=array_schema(character),
                           paragraphs=object_schema(**dict.fromkeys(slots, paragraph)))
    payload = {"model": MODEL, "input": prompt, "reasoning": {"effort": REASONING_EFFORT},
               "text": {"format": {"type": "json_schema", "name": "plotto_outline", "schema": schema}}}
    output, generation = request_deepseek(payload, api_key)
    planned = output["paragraphs"]
    if not isinstance(planned, dict) or planned.keys() != slots.keys():
        raise ValueError(f"大纲应包含全部段位：{', '.join(slots)}")
    return {**output, "paragraphs": [{**planned[slot], "P": pid} for slot, pid in slots.items()]}, generation


def load_api_key():
    api_key = os.environ.get("DEEPSEEK_API_KEY", "").strip()
    key_file = Path.home() / ".config" / "plotto" / "deepseek-api-key"
    if not api_key and key_file.is_file():
        api_key = key_file.read_text(encoding="utf-8").strip()
    if not api_key:
        raise ValueError("需要设置 DEEPSEEK_API_KEY 或配置 ~/.config/plotto/deepseek-api-key")
    return api_key


def request_deepseek(payload, api_key, *, record_response=None):
    context = ssl.create_default_context()
    system_certificates = Path("/etc/ssl/cert.pem")
    if system_certificates.is_file():
        context.load_verify_locations(cafile=str(system_certificates))
    conn = http.client.HTTPSConnection("api.deepseek.com", timeout=180, context=context)
    try:
        conn.request("POST", "/responses", json.dumps(payload, ensure_ascii=False).encode("utf-8"),
                     {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"})
        response = conn.getresponse()
        if response.status != 200:
            if record_response is not None:
                record_response({"http_status": response.status})
            raise ValueError(f"DeepSeek API 返回 HTTP {response.status}")
        result = json.loads(response.read())
    finally:
        conn.close()

    if record_response is not None:
        record_response(result)
    if result.get("status") != "completed":
        reason = (result.get("incomplete_details") or {}).get("reason") or result.get("status")
        raise ValueError(f"DeepSeek 响应未完成（{reason}）")
    content = "".join(part["text"] for item in result.get("output", []) if item["type"] == "message"
                      for part in item.get("content", []) if part["type"] == "output_text")
    if not content.strip():
        raise ValueError("DeepSeek 响应没有内容")
    return json.loads(content), {"model": result.get("model", payload["model"]), "response_id": result.get("id"),
                                 "status": result["status"], "usage": result.get("usage")}


def validate_outline(output, chain, spec):
    check_strings(output, ("title",))
    characters, paragraphs = output["characters"], output["paragraphs"]
    if not isinstance(characters, list) or not isinstance(paragraphs, list):
        raise ValueError("大纲人物和分段必须是列表")
    for character in characters:
        check_strings(character, ("symbol", "name", "role"))
    roles = {r["symbol"]: r for r in spec["role_bindings"]}
    if Counter(c["symbol"] for c in characters) != Counter(roles.keys()):
        raise ValueError("大纲人物需覆盖输入中的角色代号，每个各一次")
    for c in characters:
        name = roles[c["symbol"]].get("name", c["name"])
        if c["name"] != name:
            raise ValueError(f"大纲改变了角色 {c['symbol']} 的指定姓名")

    stage_order = []
    labels = []
    expected = abc_labels(spec)
    for p in paragraphs:
        check_strings(p, ("P", "function", "text"))
        stage_order.append(p["P"])
        if (not isinstance(p["basis"], list) or not p["basis"]
                or any(b not in spec["basis_labels"] for b in p["basis"])):
            raise ValueError("大纲段包含无效的情节依据")
        if not isinstance(p["abc"], list) or any(label not in expected for label in p["abc"]):
            raise ValueError(f"大纲段 P{p['P']} 有未指定的 ABC 标签")
        labels.extend(p["abc"])
    if stage_order != chain:
        raise ValueError("大纲的 P 序列必须与输入情节链逐项一致")
    if Counter(labels) != Counter(expected):
        raise ValueError(f"大纲需要各标一次 {', '.join(expected)}")


def save_outline(output, chain, record, spec, generation, destination):
    validate_outline(output, chain, spec)
    row_number = record["row_number"]
    paragraphs = [{**p, "paragraph_id": f"R{row_number}-D{n:02}"}
                  for n, p in enumerate(output["paragraphs"], 1)]
    characters = [{"symbols": [c["symbol"]], "name": c["name"], "role": c["role"]}
                  for c in output["characters"]]
    summaries = {label: p["text"] for p in paragraphs for label in p["abc"]}
    masterplot = {k: {**spec["target_abc"][k], "summary": summaries[label]}
                  for k, label in zip("ABC", abc_labels(spec), strict=True)}
    masterplot = expand_masterplot_b(masterplot, chain, paragraphs)
    outline = {"title": output["title"], "target_C": masterplot["C"]["clause"],
               "adaptation_constraints": spec["adaptation_constraints"],
               "masterplot": masterplot, "characters": characters,
               "paragraphs": paragraphs}
    result = {"chain": chain, "records": [{**record, "outline": outline}], "generation": generation}
    data_file = destination / f"R{row_number}_大纲.json"
    data_file.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    track = " → ".join(f"P{stage['P']} {stage.get('role', '')}".rstrip()
                       for stage in masterplot["B"]["stages"])
    clauses = " / ".join(abc_labels(spec))
    lines = [f"# {outline['title']} · DeepSeek 大纲", "", f"R{row_number} · {clauses}", "",
             f"**B 的情节链**　{track}", "",
             "## 人物", ""]
    lines.extend(f"- `{c['symbols'][0]}` {c['name']}。{c['role']}" for c in characters)
    lines.extend(["", "## 分段大纲", ""])
    for p in paragraphs:
        tags = " · ".join([p["paragraph_id"], f"P{p['P']}", *p["abc"]])
        lines.extend([f"**〔{tags}〕{p['function']}**", "", p["text"], ""])
    review_file = destination / f"R{row_number}_大纲_阅读版.md"
    review_file.write_text("\n".join(lines), encoding="utf-8")
    return data_file, review_file


def main():
    parser = argparse.ArgumentParser(description="用 DeepSeek 根据对照页的记录生成 Plotto 分段大纲")
    parser.add_argument("--spec", type=Path, default=DEFAULT_SPEC, help="轨迹号、ABC、角色及改编要求的 JSON")
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR, help="输出目录")
    parser.add_argument("--prepare", action="store_true", help="只保存本次请求的提示词")
    args = parser.parse_args()
    try:
        spec = load_spec(args.spec)
        chain, record = load_route(spec["row_number"], spec["target_abc"])
        prompt = build_prompt(chain, record, spec)
        stem = args.output_dir / f"R{record['row_number']}_大纲"
        if stem.with_suffix(".json").exists() or stem.with_name(stem.name + "_阅读版.md").exists():
            raise ValueError("此目录已有生成的大纲，请为新一轮指定另一个 --output-dir")
        args.output_dir.mkdir(parents=True, exist_ok=True)
        prompt_file = stem.with_name(stem.name + "提示词.txt")
        prompt_file.write_text(prompt, encoding="utf-8")
        print(prompt_file, flush=True)
        if args.prepare:
            return

        output, generation = request_outline(prompt, chain, spec, load_api_key())
        for saved in save_outline(output, chain, record, spec, generation, args.output_dir):
            print(saved)
    except (ValueError, KeyError, TypeError, OSError, http.client.HTTPException) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
