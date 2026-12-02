"""Build and sample a pool of audited original Plotto routes."""

import argparse
from collections import Counter
import json
from pathlib import Path
import random
from time import perf_counter


OUT = Path(__file__).resolve().parent
PREP = OUT.parent
SOURCE = PREP.parent / 'plotto-all-relations'
CLEAN_CONTINUITY = '规则与模型筛查未发现明显冲突'
CLEAN_REALISM = '现有短纲内未筛出明确的现实障碍'
HARD_FAILURES = {'确认直读冲突', '角色代号与正文称谓不一致'}
POSITIONS = ['lead_up', 'main_conflict', 'carry_on']

# These patterns were checked against the actual three-stage English in the strict catalog.
HARD_TAILS = {
    ('943b', '136'): '囚犯 A 已死，末段再要求活着的 A 在两个选项中行动。',
    ('1020', '576b'): '先写 A 得知 B 已死，末段却要求活着的 B 在 A 死后行动。',
    ('1242b', '1462'): 'B 去世后才遗赠财产，末段又由同一 B 得知实情并纠正错误。',
}
REVIEW_TAILS = {
    ('416', '588'): '核心先写 B 死亡，末段写 B 临终告白，需要重排或写成同一临终场景。',
    ('640', '557a'): '两段都写 A 死亡，需要把死因及共谋接成同一事件。',
    ('907', '943a'): '两段都写 A 死亡，需要把结局写成同一事件。',
    ('943b', '80b'): '两段都写 A 死亡，需建立狱中死亡和情感抉择之间的共同因果。',
    ('1242b', '1041'): '两段都写 B 死亡，立遗嘱、接受遗赠和意外的先后需要并拢。',
}
SELECTED_GROUPS = ('T1-01', 'T2-01', 'T3-01', 'T4-01', 'T5-01',
                   'T6-01', 'T6-02', 'T7-01', 'T7-02', 'T8-01')


def rows(path):
    with path.open(encoding='utf-8') as stream:
        return [json.loads(line) for line in stream]


def write_rows(name, items):
    data = ''.join(json.dumps(item, ensure_ascii=False) + '\n' for item in items)
    (OUT / name).write_text(data, encoding='utf-8')


def effective_stage(stage):
    return (stage['P'], stage['en'], stage.get('section'), stage.get('option_numbers', []),
            stage.get('operations', []), stage.get('notes', []))


def select_groups(catalog, pool):
    pairs = {row['id']: row for row in rows(PREP / 'T1-T9/T1-T9_对比链路.jsonl')}
    audits = {row['id']: row for row in rows(PREP / '第三批/reviewed_B_contrasts.jsonl')}
    eligible = {row['route_id'] for row in pool}
    selected = []
    for group_id in SELECTED_GROUPS:
        pair = pairs[group_id]
        left, right = (catalog[pair[side]['strict_source_row_numbers'][0]] for side in ('left', 'right'))
        for route, side in ((left, 'left'), (right, 'right')):
            assert route['id'] == pair[side]['route_id'], (group_id, side)
            assert list(map(effective_stage, route['stages'])) == list(
                map(effective_stage, pair[side]['stages'])), (group_id, side)
        note = pair['adaptation_check_zh']
        change = pair['changes_zh']
        if group_id == 'T7-02':
            right = catalog[4779]
            assert right['P'] == ['406', '420', '429a']
            assert effective_stage(left['stages'][0]) == effective_stage(right['stages'][1])
            note = ('两边保留完整的 P420 和夫妻角色关系，分别位于前置和核心。'
                    '新候选的 P429a 将冒险落实为隐名进入地下世界，写作时将决定冒险和实际出走分开。')
            change = 'P420 从左侧前置变为右侧核心；右侧改用 406 铺垫新婚冲突，以 429a 承接冒险。'
        if group_id == 'T8-01':
            assert left['P'][1] == '737b' and right['P'][1] == '737c'
            assert all(effective_stage(left['stages'][i]) == effective_stage(right['stages'][i]) for i in (0, 2))
        assert left['id'] in eligible and right['id'] in eligible, group_id
        item = {'group_id': group_id, 'fixed_zh': pair['fixed_zh'], 'changes_zh': change,
                'adaptation_check_zh': note, 'planned_supervision': pair['supervision'],
                'status': pair['status']}
        for key in ('opening_A_evidence', 'fixed_BC', 'prior_audit_id', 'local_b', 'target_P'):
            if key in pair:
                item[key] = pair[key]
        item['target_ABC'] = {side: pair[side]['target_ABC'] for side in ('left', 'right')}
        if group_id == 'T3-01':
            audit = audits[pair['prior_audit_id']]
            item['B_evidence'] = {side: audit[side + '_B_evidence'] for side in ('left', 'right')}
        add_pair(selected, item, left, right, eligible)

    audit = audits['B03-03']
    left, right = (catalog[audit[side]['strict_row_numbers'][0]] for side in ('left', 'right'))
    for side, route in (('left', left), ('right', right)):
        assert audit[side]['id'] == route['id']
    add_pair(selected, {'group_id': 'T3-02', 'prior_audit_id': audit['id'],
                        'fixed_zh': '同一位受娇惯而未经世事的青年；同样由磨难走向品格改变。' + audit['shared_AC_zh'],
                        'changes_zh': 'B17 以长期劳作换取教育 → B19 在荒野中求生。',
                        'status': audit['use_status'], 'adaptation_check_zh': audit['conditions_zh'],
                        'planned_supervision': {'A': 'same_target', 'B': 'different_main_conflict_after_verification',
                                                'C': 'same_target_after_verification', 'lead_P': 'same', 'carry_P': 'same'},
                        'target_ABC': {
                            'left': {'A': audit['A'], 'B': left['B'], 'C': audit['C']},
                            'right': {'A': audit['A'], 'B': right['B'], 'C': audit['C']}},
                        'B_evidence': {side: audit[side + '_B_evidence'] for side in ('left', 'right')}},
             left, right, eligible)

    reviewed = {row['id']: row for row in rows(PREP / '第二批/curated_abc_pairs.jsonl')}
    for group_id, audit_id in (('T4-02', 'T4-C02'), ('T5-02', 'T5-P02')):
        audit = reviewed[audit_id]
        left, right = (catalog[audit[side]['strict_row_numbers'][0]] for side in ('left', 'right'))
        for side, route in (('left', left), ('right', right)):
            assert audit[side]['route_id'] == route['id'] and audit[side]['P'] == route['P']
        fixed = ('固定 A2／B23 和前置 954、核心 539a。' if group_id == 'T4-02'
                 else '固定 A2／B23／C1 和末段 386。')
        add_pair(selected, {
            'group_id': group_id, 'prior_audit_id': audit_id, 'changes_zh': audit['change_zh'],
            'fixed_zh': fixed, 'status': audit['use_status'],
            'adaptation_check_zh': audit['review_note_zh'],
            'planned_supervision': pairs[group_id.replace('02', '01')]['supervision'],
            'target_ABC': {side: dict(zip(('A', 'B', 'C'), audit[side]['ABC'], strict=True))
                           for side in ('left', 'right')}}, left, right, eligible)

    selected.sort(key=lambda row: row['group_id'])
    assert {row['group_id'].split('-')[0] for row in selected} == {f'T{i}' for i in range(1, 9)}
    write_rows('本轮对照轨迹.jsonl', selected)
    return selected


def add_pair(selected, item, left, right, eligible):
    group_id = item['group_id']
    task = group_id.split('-')[0]
    assert {left['id'], right['id']} <= eligible, group_id
    x, y = (list(map(effective_stage, route['stages'])) for route in (left, right))
    for side, route in (('left', left), ('right', right)):
        target = item['target_ABC'][side]
        if target:
            assert target['B'] == route['B'] and target['C'] in route['C'], group_id
        item[side] = {key: route[key] for key in ('id', 'P', 'B', 'C', 'strict_row_numbers', 'stages')}
    if task == 'T1':
        assert left['id'] == right['id'] and x == y
    if task == 'T2':
        fixed = item['fixed_BC']
        assert left['B'] == right['B'] == fixed['B'] and fixed['C'] in set(left['C']) & set(right['C'])
        for side, route, value in (('left', left, True), ('right', right, False)):
            proof = item['opening_A_evidence'][side]
            core = route['stages'][1]
            assert proof['value'] is value and proof['quote_en'] in core['en'], group_id
            assert (proof['P'], proof['source_line']) == (core['P'], core['source']), group_id
    if task == 'T3':
        assert x[0] == y[0] and x[2] == y[2] and left['B'] != right['B']
    if task == 'T4':
        assert x[:2] == y[:2] and x[2] != y[2] and left['B'] == right['B']
        assert item['target_ABC']['left']['C'] != item['target_ABC']['right']['C']
    if task == 'T5':
        assert x[0] != y[0] and x[1] != y[1] and x[2] == y[2]
        assert item['target_ABC']['left'] == item['target_ABC']['right']
    if task == 'T6':
        assert left['B'] == right['B'] and x[1] != y[1]
    if task == 'T7':
        p, q = item['target_P']
        assert x != y and [s for s in x if s[0] == p] == [s for s in y if s[0] == q]
        assert p in left['P'] and q in right['P']
    if task == 'T8':
        assert x[0] == y[0] and x[2] == y[2] and x[1] != y[1]
    selected.append(item)


def prepare_routes(count, seed):
    started = perf_counter()
    strict = rows(SOURCE / 'Plotto_9369条原书引用情节链_中英对照.jsonl')
    audit = rows(SOURCE / 'Plotto_9432条链路_逐条核验.jsonl')
    by_number = {item['row_number']: (row, item) for row in audit for item in row['records']}
    outside = {row['route_id'] for row in rows(PREP / '第三批/available_strict_routes_outside_embargo.jsonl')}
    catalog = {row['strict_row_numbers'][0]: row for row in rows(PREP / '第二批/routes.jsonl')
               if row['strict_row_numbers']}
    pool, needs_review, embargo, failures = [], [], [], []
    new_failures = []
    seen_numbers = set()
    for entry in strict:
        for record in entry['records']:
            number = record['row_number']
            seen_numbers.add(number)
            route = catalog[number]
            audit_row, check = by_number[number]
            stages = route['stages']
            assert entry['chain'] == route['P'] == audit_row['chain'], number
            assert (record['B'], record['C']) == (route['B'], route['C']), number
            assert check['source_lines'] == [stage['source'] for stage in stages], number
            assert [(s['P'], s['en']) for s in stages] == [(s['P'], s['en']) for s in record['stages']], number
            assert [stage['position'] for stage in stages] == POSITIONS, number
            assert route['original_reference'] and route['strict_row_numbers'] == [number], number
            assert all(stage['zh'] for stage in stages), number
            result = check['semantic_review']
            item = {'route_id': route['id'], 'P': route['P'], 'source_row_number': number,
                    'continuity': result['continuity'], 'realism': result['realism']}
            tail = tuple(route['P'][1:])
            hard_reason = HARD_TAILS.get(tail) if all(s['complete'] for s in stages[1:]) else None
            if (stages[0].get('ref') == '499b tr A & B' and 'his wife, A' in stages[0]['en']
                    and 'her husband, A' in stages[1]['en']):
                hard_reason = '499b 只交换人物代号，仍称 A 是妻子，核心又把 A 写成丈夫。'
            if tail in REVIEW_TAILS and all(s['complete'] for s in stages[1:]):
                item['reason_zh'] = REVIEW_TAILS[tail]
            if route['core'] == '476b' and 'proposition A makes to her' in stages[1]['en']:
                item['reason_zh'] = 'A-3 发出威胁，原文却把提议归于丈夫 A，需要先核对施动者。'
            if result['continuity'] in HARD_FAILURES:
                failures.append(item)
            elif hard_reason:
                new_failures.append({**item, 'status': 'excluded_after_close_reading', 'reason_zh': hard_reason})
            elif route['id'] not in outside:
                embargo.append(item)
            elif 'reason_zh' in item or (result['continuity'], result['realism']) != (CLEAN_CONTINUITY, CLEAN_REALISM):
                needs_review.append(item)
            else:
                pool.append(item)
    assert seen_numbers == catalog.keys()
    indexed_seconds = perf_counter() - started

    # The pilot draws distinct trajectories. Keep every eligible citation for provenance.
    unique = {}
    for item in pool:
        unique.setdefault(tuple(item['P']), item)
    candidates = list(unique.values())
    rng = random.Random(seed)
    draw_started = perf_counter()
    for _ in range(1000):
        rng.sample(candidates, count)
    draw_mean_ms = (perf_counter() - draw_started) * 1000 / 1000
    drawn = random.Random(seed).sample(candidates, count)
    strict_sequences = {tuple(row['chain']) for row in strict}
    rejected = [{'P': row['chain'], 'continuity': row['semantic_status'],
                 'source_row_numbers': [item['row_number'] for item in row['records']],
                 'in_strict_pool': tuple(row['chain']) in strict_sequences,
                 'status': 'excluded_in_prior_audit'}
                for row in audit if row['semantic_status'] in HARD_FAILURES]
    selected = select_groups(catalog, pool)
    summary = {
        'strict_sequences': len(strict), 'strict_source_records': len(catalog),
        'embargo_records': len(embargo), 'strict_hard_failure_records': len(failures),
        'new_strict_hard_failure_records': len(new_failures),
        'audited_hard_failure_sequences': dict(Counter(row['continuity'] for row in rejected)),
        'needs_review_records': len(needs_review),
        'needs_review_sequences': len({tuple(row['P']) for row in needs_review}),
        'needs_review_continuity': dict(Counter(row['continuity'] for row in needs_review)),
        'needs_review_realism': dict(Counter(row['realism'] for row in needs_review)),
        'fast_pool_records': len(pool), 'fast_pool_sequences': len(candidates),
        'fast_pool_source_B_coverage': len({catalog[row['source_row_number']]['B'] for row in pool}),
        'index_and_filter_seconds': round(indexed_seconds, 4),
        'draw_count': count, 'draw_seed': seed, 'draw_rounds': 1000,
        'mean_draw_ms': round(draw_mean_ms, 6),
        'selected_groups': len(selected),
        'selected_distinct_sequences': len({tuple(group[side]['P']) for group in selected for side in ('left', 'right')}),
    }
    assert sum(map(len, (pool, needs_review, embargo, failures, new_failures))) == len(catalog)
    write_rows('快速池.jsonl', pool)
    write_rows('需复核轨迹.jsonl', needs_review)
    write_rows('确认问题轨迹.jsonl', rejected + failures + new_failures)
    write_rows('测速抽样.jsonl', drawn)
    (OUT / '采样统计.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n',
                                       encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seed', type=int, default=20261130)
    parser.add_argument('--count', type=int, default=12)
    args = parser.parse_args()
    prepare_routes(args.count, args.seed)
