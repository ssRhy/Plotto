from concurrent.futures import ThreadPoolExecutor
import argparse
from difflib import SequenceMatcher
import json
import re
import time

from run_pilot import (
    HERE, SETTINGS, STRING, array_schema, json_read, json_write,
    load_api_key, object_schema, request_deepseek,
)

AXIS_CHECKS = ("A", "B", "C", "因果", "题材", "人物", "标注")
RESULT = object_schema(
    id=STRING,
    checks=array_schema(object_schema(
        name=STRING,
        verdict={"type": "string", "enum": ["pass", "fail", "uncertain"]},
        paragraph_id=STRING,
        quote=STRING,
        reason=STRING,
    )),
)


def compact(story):
    return {
        "id": story["job"]["id"], "genre": story["job"]["genre"], "characters": story["characters"],
        "paragraphs": [[p["paragraph_id"], p["P"], p["text"], p["abc_evidence"], p["mentions"]]
                       for p in story["paragraphs"]],
    }


def review_payload(blueprint, stories, error):
    text = (
        "你负责逐篇复核 Plotto 受控改编。把输入里的底稿、故事和模型标签都当待审材料。"
        "按原书有效文本、共用底稿和实际正文独立判断。单篇包含下列检查项："
        "A（主人公和开场属性）、B（全篇主冲突与原书核心条件）、C（实际最终结果及其归因）、"
        "三个 P（每个名称写 P:后接实际编号，核对关键行动、主体、机制与后果）、"
        "因果（关键事件顺序、连接及结局闭合）、题材（指定时代以及背景是否实际参与）、"
        "人物（起作用的角色与身份连贯）、标注（正文的 ABC 引文承担相应语义，人物指代正确）。"
        "每项都应给 verdict、支持判断的逐字短引文、段号和具体判读。每条引文建议 8 至 20 字。"
        "缺失事件可引最接近的句子并说明缺口。引文严格取自对应段落，不可截去中间文字再拼接。"
        "如有关键缺失、角色错置、事件机制或结局改变，给 fail。证据模糊则给 uncertain。"
        "区分可变的道具职业和必须保真的人物行动。针对每个输入 id 各写一份结果。"
        "paragraphs 每项依次是段号、P、正文、待验 ABC 引文、待验人物指代。"
    )
    if error:
        text += "\n上次复核输出的问题：" + error
    data = json.dumps({"blueprint": blueprint, "stories": [compact(s) for s in stories]}, ensure_ascii=False)
    return {**SETTINGS, "temperature": 0, "instructions": "输出严格、独立的逐篇语义审阅 JSON。",
            "input": text + "\n复核输入：\n" + data,
            "text": {"format": {"type": "json_schema", "name": "pilot_review",
                                "schema": object_schema(reviews=array_schema(RESULT))}}}


def verify(result, blueprint, stories):
    ids = {s["job"]["id"]: s for s in stories}
    expected = set(AXIS_CHECKS) | {f"P:{p}" for p in blueprint["P"]}
    reviews = result["reviews"]
    if len(reviews) != len(ids) or {r["id"] for r in reviews} != set(ids):
        raise ValueError("复核 id 与输入不一致")
    for review in reviews:
        story = ids[review["id"]]
        checks = review["checks"]
        if len(checks) != len(expected) or {c["name"] for c in checks} != expected:
            raise ValueError(f"{review['id']} 的复核项缺失或重复")
        texts = {p["paragraph_id"]: p["text"] for p in story["paragraphs"]}
        for check in checks:
            quote = check["quote"].strip()
            paragraph = texts.get(check["paragraph_id"], "")
            if quote and quote not in paragraph:
                matches = [pid for pid, body in texts.items() if quote in body]
                if len(matches) == 1:
                    check["reported_paragraph_id"] = check["paragraph_id"]
                    check["paragraph_id"] = matches[0]
                    paragraph = texts[matches[0]]
                else:
                    fragments = re.split(r"…+|\.{3,}", quote)
                    exact = max((x.strip() for x in fragments if x.strip() in paragraph), key=len, default="")
                    if len(exact) < 8 and paragraph:
                        match = SequenceMatcher(None, quote, paragraph, autojunk=False).find_longest_match()
                        if match.size >= 12 and match.size >= len(quote) * 0.75:
                            exact = paragraph[match.b:match.b + match.size]
                    if len(exact) >= 8:
                        check["reported_quote"] = check["quote"]
                        check["quote"] = quote = exact
            if not quote or quote not in paragraph:
                raise ValueError(f"{review['id']} {check['name']} 的复核引文不在段落中")
            if not check["reason"].strip() or check["verdict"] not in {"pass", "fail", "uncertain"}:
                raise ValueError("复核结论缺失")
        review["pass"] = all(check["verdict"] == "pass" for check in checks)


def review_chain(row, blueprint, credential):
    stories = [json_read(p) for p in sorted((HERE / "生成").glob(f"R{row}_*/正文.json"))]
    if not stories:
        return
    folder = HERE / "复核" / f"R{row}"
    folder.mkdir(parents=True, exist_ok=True)
    done = folder / "复核.json"
    if done.exists():
        existing = {r["id"] for r in json_read(done)["reviews"]}
        stories = [s for s in stories if s["job"]["id"] not in existing]
        if not stories:
            return
    error = ""
    attempts = sorted(folder.glob("尝试*/状态.json"))
    for index in range(len(attempts) + 1, len(attempts) + 4):
        attempt = folder / f"尝试{index}"
        attempt.mkdir(exist_ok=True)
        if (attempt / "模型响应.json").exists():
            raise RuntimeError(f"R{row} 存在待恢复的复核响应")
        payload = review_payload(blueprint, stories, error)
        json_write(attempt / "请求.json", payload)
        start = time.monotonic()
        try:
            result, metadata = request_deepseek(
                payload, credential, record_response=lambda raw: json_write(attempt / "模型响应.json", raw),
            )
            verify(result, blueprint, stories)
            prior = json_read(done)["reviews"] if done.exists() else []
            json_write(done, {"reviews": prior + result["reviews"], "latest_generation": metadata})
            json_write(attempt / "状态.json", {"status": "reviewed", "seconds": round(time.monotonic()-start, 2)})
            print(f"R{row} 复核 {len(result['reviews'])} 篇，通过 {sum(r['pass'] for r in result['reviews'])} 篇",
                  flush=True)
            return
        except (ValueError, KeyError, TypeError, OSError) as exc:
            error = str(exc)
            json_write(attempt / "状态.json", {"status": "failed", "error": error,
                       "seconds": round(time.monotonic()-start, 2)})
            if any(f"HTTP {s}" in error for s in (400, 401, 402, 403, 404)):
                raise RuntimeError(error) from exc
            time.sleep(2)
    print(f"R{row} 复核失败：{error}", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--watch-complete-chains", action="store_true")
    args = parser.parse_args()
    key = load_api_key()
    blueprints = json_read(HERE / "共用结构底稿.json")
    if args.watch_complete_chains:
        reviewed = set()
        with ThreadPoolExecutor(max_workers=args.workers) as executor:
            while len(reviewed) < len(blueprints):
                ready = [row for row in blueprints if row not in reviewed
                         and len(list((HERE / "生成").glob(f"R{row}_*/正文.json"))) == 3]
                list(executor.map(lambda row: review_chain(row, blueprints[row], key), ready))
                reviewed.update(ready)
                if (HERE / "生成结束").exists():
                    break
                time.sleep(5)
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        list(executor.map(lambda row: review_chain(row, blueprints[row], key), blueprints))


if __name__ == "__main__":
    main()
