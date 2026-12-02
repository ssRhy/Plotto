from collections import Counter
from itertools import combinations
from statistics import median

from run_pilot import GENRES, HERE, json_read, json_write

# Per-million USD from the official Flash pricing table as checked for this run.
FLASH_PRICES = {"off_peak": (0.003, 0.15, 0.6), "peak": (0.006, 0.3, 1.2)}


def costs(folder):
    cache, fresh, output, charges, unknown, attempts = 0, 0, 0, 0, 0, 0
    for request in (HERE / folder).glob("*/尝试*/请求.json"):
        attempts += 1
        response = request.with_name("模型响应.json")
        raw = json_read(response) if response.exists() else {}
        if raw.get("http_status"):
            charges += 1
            continue
        usage = raw.get("usage") or {}
        if not usage:
            unknown += 1
            continue
        hit = (usage.get("input_tokens_details") or {}).get("cached_tokens") or 0
        cache += hit
        fresh += usage["input_tokens"] - hit
        output += usage["output_tokens"]
    price = {key: sum(n * p for n, p in zip((cache, fresh, output), rate, strict=True)) / 1e6
             for key, rate in FLASH_PRICES.items()}
    return {"attempts": attempts, "http_errors": charges, "usage_missing": unknown,
            "cache_hit_tokens": cache, "non_cached_input_tokens": fresh, "output_tokens": output,
            **{f"estimated_usd_{key}": round(value, 6) for key, value in price.items()}}


def evidence(review, names=None):
    return {c["name"]: {k: c[k] for k in ("paragraph_id", "quote", "reason")}
            for c in review["checks"] if names is None or c["name"] in names}


def core_pairs(groups, accepted, reviews):
    def record(left, right, kind, dimensions):
        return {"type": kind, "left": left, "right": right, "dimensions": dimensions,
                "evidence": {left: evidence(reviews[left]), right: evidence(reviews[right])}}

    pairs = []
    for group in groups:
        rows = list(group["routes"])
        for row in rows:
            ids = [f"R{row}_{g}" for g in GENRES if f"R{row}_{g}" in accepted]
            for left, right in combinations(ids, 2):
                pairs.append(record(left, right, "同链跨题材", {k: "same" for k in ("A", "B", "C", "P")}))
        for genre in GENRES:
            ids = [f"R{row}_{genre}" for row in rows if f"R{row}_{genre}" in accepted]
            for left, right in combinations(ids, 2):
                rows_pair = {accepted[j]["job"]["source_row"] for j in (left, right)}
                structural = "uncertain" if rows_pair in ({6057, 6059}, {6058, 6060}) else "different"
                pairs.append(record(left, right, "同ABC同题材换链",
                                    {"A": "same", "B": "same", "C": "same", "P": structural}))

    decisions = HERE / "单因素判定.json"
    if decisions.exists():
        for d in json_read(decisions):
            if d["left"] not in accepted or d["right"] not in accepted:
                continue
            pair = record(d["left"], d["right"], f"跨组{d['axis']}变化", d["dimensions"])
            pair["pair_review"] = d["evidence"]
            pair["changed_chain_slots"] = [i for i, (a, b) in enumerate(zip(
                accepted[d["left"]]["P"], accepted[d["right"]]["P"], strict=True), 1) if a != b]
            for side in ("left", "right"):
                passage = d["evidence"][side]
                story = accepted[d[side]]
                paragraph = next(p for p in story["paragraphs"] if p["paragraph_id"] == passage["paragraph_id"])
                assert passage["quote"] and passage["quote"] in paragraph["text"], d[side]
            pairs.append(pair)
    return pairs


def main():
    jobs = json_read(HERE / "任务清单.json")
    groups = json_read(HERE / "选链.json")
    blueprints = json_read(HERE / "共用结构底稿.json")
    stories = {p.parent.name: json_read(p) for p in (HERE / "生成").glob("*/正文.json")}
    reviews = {r["id"]: r for p in (HERE / "复核").glob("*/复核.json") for r in json_read(p)["reviews"]}
    overrides = HERE / "人工复核修正.json"
    if overrides.exists():
        for change in json_read(overrides):
            review = reviews[change["id"]]
            check = next(c for c in review["checks"] if c["name"] == change["name"])
            p = next(p for p in stories[change["id"]]["paragraphs"] if p["paragraph_id"] == change["paragraph_id"])
            assert change["quote"] in p["text"] and change["quote"], change["id"]
            check.update({k: change[k] for k in ("verdict", "paragraph_id", "quote", "reason")})
            check["manual_override"] = True
            review["pass"] = all(c["verdict"] == "pass" for c in review["checks"])
    assert set(reviews) <= set(stories)
    accepted = {k: v for k, v in stories.items() if reviews.get(k, {}).get("pass")}
    pairs = core_pairs(groups, accepted, reviews)
    first_pass = 0
    outcomes = []
    for job in jobs:
        key = job["id"]
        state = (HERE / "生成" / key / "尝试1" / "状态.json")
        first = state.exists() and json_read(state)["status"] == "structural_pass"
        first_pass += first
        status = ("accepted" if key in accepted else "semantic_rejected" if key in reviews else
                  "review_pending" if key in stories else "generation_failed")
        outcomes.append({**job, "status": status, "first_structure_pass": first,
                         "hanzi": stories[key]["hanzi"] if key in stories else None,
                         "review": reviews.get(key)})
    metrics = {
        "planned": len(jobs), "generated": len(stories), "reviewed": len(reviews),
        "accepted": len(accepted), "first_attempt_structure_pass": first_pass,
        "outcomes": dict(Counter(x["status"] for x in outcomes)),
        "semantic_issues": dict(Counter(c["name"] for r in reviews.values() for c in r["checks"] if c["verdict"] != "pass")),
        "pairs_by_type": dict(Counter(p["type"] for p in pairs)),
        "same_abc_different_chain_pairs": sum(p["type"] == "同ABC同题材换链" and p["dimensions"]["P"] == "different" for p in pairs),
        "pair_review_outcomes": dict(Counter(
            item["status"] for item in json_read(HERE / "单因素复核.json")
        )) if (HERE / "单因素复核.json").exists() else {},
        "complete_eligible_triples": sum(all(f"R{row}_{genre}" in accepted for genre in GENRES) for row in blueprints),
        "costs": {folder: costs(folder) for folder in ("生成", "复核")},
        "genre": {},
    }
    for genre in GENRES:
        produced = [s["hanzi"] for s in stories.values() if s["job"]["genre"] == genre]
        metrics["genre"][genre] = {
            "produced": len(produced),
            "reviewed": sum(stories[k]["job"]["genre"] == genre for k in reviews),
            "accepted": sum(s["job"]["genre"] == genre for s in accepted.values()),
            "hanzi": {"min": min(produced), "median": median(produced), "max": max(produced)} if produced else None,
        }
    json_write(HERE / "逐篇验收.json", outcomes)
    json_write(HERE / "核验配对.json", pairs)
    json_write(HERE / "汇总.json", metrics)

    lines = [
        "# Plotto 对比学习 Pilot",
        "",
        f"首批计划 {len(jobs)} 篇，{len(stories)} 篇通过程序校验并保存正文，"
        f"{len(reviews)} 篇完成语义复核，{len(accepted)} 篇通过全部验收。",
        f"首次正文请求程序通过 {first_pass}/{len(jobs)}。最终有效故事占计划量 {len(accepted)/len(jobs):.1%}。",
        f"同一条链的三个题材版本全部合格的链有 {metrics['complete_eligible_triples']}/{len(blueprints)} 条。",
        "",
        "## 题材与篇幅",
        "",
        "| 题材 | 已生成 | 已复核 | 合格 | 汉字数最小／中位／最大 |",
        "| --- | ---: | ---: | ---: | --- |",
    ]
    for genre, row in metrics["genre"].items():
        span = "／".join(str(v) for v in row["hanzi"].values()) if row["hanzi"] else "—"
        lines.append(f"| {genre} | {row['produced']} | {row['reviewed']} | {row['accepted']} | {span} |")
    lines += ["", "## 配对与失败原因", ""]
    lines += [f"- {kind} · {count} 对" for kind, count in metrics["pairs_by_type"].items()]
    lines += [f"- 同 ABC 同题材对照里，情节链差异有证据的为 {metrics['same_abc_different_chain_pairs']} 对。"]
    lines += [f"- 单因素候选逐对复核 {kind} · {count} 对" for kind, count in metrics["pair_review_outcomes"].items()]
    lines += [f"- {kind} 语义未通过 · {count} 项" for kind, count in metrics["semantic_issues"].items()]
    lines += [
        "",
        "逐篇语义复核采用独立调用，按原书和正文逐项判定，并保存段号和逐字引文。"
        "生成与复核使用同一家模型服务。复核引文经程序校对，人工抽核结果若有修正写入汇总。",
        "跨组比较只为有证据的维度给标签。A 对照具体比较 A2 主角婚姻属性，"
        "左侧 A1 的恋爱属性可以同时在右侧成立。其他有变化的维度以实际配对记录为准。",
        "",
        "## API 成本",
        "",
    ]
    low = high = 0
    for folder, row in metrics["costs"].items():
        a, b = row["estimated_usd_off_peak"], row["estimated_usd_peak"]
        low += a
        high += b
        lines.append(f"- {folder} · {row['attempts']} 次请求，基于已返回用量估算 US${a:.4f}–{b:.4f}。"
                     f"有 {row['usage_missing']} 次缺少用量回执。")
    if accepted:
        lines.append(f"- 每篇合格故事的生成加复核成本估算 US${low/len(accepted):.4f}–{high/len(accepted):.4f}。")
    lines += [
        "",
        "成本区间按全部离峰与全部高峰的公开单价分别计算。"
        "[DeepSeek 模型与计费](https://api-docs.deepseek.com/quick_start/pricing/)",
        "",
        "## 文件",
        "",
        "- [选链和逐链改编注记](选链.json)",
        "- [36 份共用结构底稿](共用结构底稿.json)",
        "- [108 项任务清单](任务清单.json)",
        "- [逐篇验收](逐篇验收.json)",
        "- [核验配对](核验配对.json)",
        "- [统计明细](汇总.json)",
        "- 小说正文和请求回执位于 `生成`，语义判读和引文位于 `复核`。",
        "",
    ]
    (HERE / "Pilot报告.md").write_text("\n".join(lines), encoding="utf-8")
    print(metrics)


if __name__ == "__main__":
    main()
