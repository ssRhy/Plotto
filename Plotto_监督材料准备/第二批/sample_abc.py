"""Make compact sampling blocks from concrete source-reference resolutions."""
from collections import defaultdict, Counter
from hashlib import sha256
from itertools import combinations
import json
import re

from evidence import OUT, jsonl, write


def signature(stage):
    return (stage['P'], stage['en'], tuple(stage.get('notes', [])))


def instance_id(sig):
    return sha256(json.dumps(sig, ensure_ascii=False).encode()).hexdigest()[:20]


def sides(route):
    return tuple(tuple(signature(stage) for stage in route['stages'] if stage['position'] == position)
                 for position in ('lead_up', 'main_conflict', 'carry_on'))


def rank(route):
    return (not bool(route['strict_row_numbers']), not route['engine_exact_text'], route['id'])


catalog = list(jsonl(OUT / 'routes.jsonl'))
strict = sorted((row for row in catalog if row['strict_row_numbers']), key=rank)
assert sum(len(row['strict_row_numbers']) for row in strict) == 9385
bad = {r['id'] for r in catalog if any(check['close_reading_completed'] and
       check['continuity'] in ('确认直读冲突', '角色代号与正文称谓不一致') for check in r['existing_continuity_checks'])}

# Explicit clues are used to propose changes in viewpoint on a fixed outline.
A_patterns = {
    1: re.compile(r"\bA(?:,? (?:is |and B are )?)in love with\b|\bA loves\b", re.I),
    2: re.compile(r"\bA,? (?:is )?(?:married to|husband of)\b|\bA and B, man and wife\b|\bhis wife, B\b", re.I),
    4: re.compile(r"\bA,? (?:labors under the mistaken belief|through mistaken judgment|commits a transgression)\b", re.I),
    8: re.compile(r"\bA,? (?:on his sacred honor|on his honor|in order to carry out an obligation)\b", re.I),
}

blocks_B = defaultdict(dict)
blocks_C = defaultdict(dict)
blocks_BC = defaultdict(dict)
blocks_P = defaultdict(dict)
bc_by_core = defaultdict(dict)
blocks_A = {}

for route in sorted(catalog, key=rank):
    if not route['original_reference'] or route['id'] in bad:
        continue
    pre, main, after = sides(route)
    if pre and after:
        effective = (pre, main, after)
        bc_by_core[route['B']].setdefault((main, effective), route)
        for stage in route['stages']:
            key = signature(stage)
            blocks_P[key].setdefault(effective, (route['id'], stage['position']))
        for C in route['C']:
            if C == 15:
                continue
            blocks_B[(pre, after, C)].setdefault((route['B'], main), route)
            blocks_C[(pre, main, route['B'])].setdefault((C, after), route)
            blocks_BC[(route['B'], C)].setdefault(effective, route)
            if route['strict_row_numbers'] and (effective, C) not in blocks_A:
                matches = {}
                for A, pattern in A_patterns.items():
                    for stage in route['stages']:
                        if stage['position'] == 'carry_on':
                            continue
                        match = pattern.search(stage['en'])
                        if match:
                            matches[A] = {'P': stage['P'], 'quote_en': match[0]}
                            break
                if len(matches) > 1:
                    blocks_A[effective, C] = {'route_id': route['id'], 'B': route['B'], 'C_index': C,
                                              'A_clues': matches, 'status': 'overlapping_A_clues_needs_focus'}

change_B = []
change_C = []
same_BC = []
same_B = []
same_P = []

for (pre, after, C), alternatives in blocks_B.items():
    if len({B for B, _ in alternatives}) > 1:
        change_B.append({'shared_lead_up': [x[0] for x in pre], 'shared_carry_on': [x[0] for x in after],
                         'C_index': C, 'A_status': 'needs_text_evidence', 'B_status': 'source_labels_only',
                         'candidates': [{'B': B, 'P': route['core'], 'route_id': route['id']}
                                        for (B, _), route in alternatives.items()]})

for (pre, main, B), alternatives in blocks_C.items():
    C_ids = {C for C, _ in alternatives}
    endings = {after for _, after in alternatives}
    if len(C_ids) > 1 and len(endings) > 1:
        change_C.append({'shared_lead_up': [x[0] for x in pre], 'shared_core': main[0][0], 'source_B': B,
                         'A_status': 'needs_text_evidence', 'C_status': 'terminal_index_only',
                         'candidates': [{'C': C, 'tail': [x[0] for x in after], 'route_id': route['id']}
                                        for (C, after), route in alternatives.items()]})

for (B, C), alternatives in blocks_BC.items():
    if len(alternatives) > 1:
        same_BC.append({'source_B': B, 'C_index': C, 'A_status': 'unassigned',
                        'candidates': [{'route_id': route['id'], 'core': route['core']}
                                       for route in alternatives.values()]})

for B, alternatives in bc_by_core.items():
    if len({main for main, _ in alternatives}) > 1:
        grouped = defaultdict(list)
        for route in alternatives.values():
            grouped[route['core']].append(route['id'])
        same_B.append({'source_B': B, 'B_status': 'source_labels_only',
                       'different_core_candidates': dict(grouped)})

for sig, block in blocks_P.items():
    if len(block) > 1:
        same_P.append({'effective_id': instance_id(sig), 'P': sig[0], 'effective_en': sig[1],
                       'notes': list(sig[2]), 'occurrences': list(block.values())})

write(OUT / 'change_B_blocks.jsonl', change_B)
write(OUT / 'change_A_blocks.jsonl', blocks_A.values())
write(OUT / 'change_C_blocks.jsonl', change_C)
write(OUT / 'same_BC_change_chain_blocks.jsonl', same_BC)
write(OUT / 'same_B_different_core_blocks.jsonl', same_B)
write(OUT / 'same_effective_P_different_routes.jsonl', same_P)

curated = list(jsonl(OUT / 'curated_abc_pairs.jsonl')) if (OUT / 'curated_abc_pairs.jsonl').exists() else []
lookup = {r['id']: r for r in catalog}
for sample in curated:
    left, right = [lookup[sample[side]['route_id']] for side in ('left', 'right')]
    assert left['original_reference'] and right['original_reference']
    for side, route in [('left', left), ('right', right)]:
        side_data = sample[side]
        assert side_data['P'] == route['P'] and side_data['ABC'][1] == route['B']
        assert side_data['ABC'][2] in route['C']
        assert side_data['ABC'][0] < 15
    A, B, C = sample['left']['ABC']
    a, b, c = sample['right']['ABC']
    expected = {'A': (True, False, False), 'B': (False, True, False),
                'C': (False, False, True), 'chain': (False, False, False)}[sample['axis']]
    assert (A != a, B != b, C != c) == expected
    if sample['axis'] == 'A':
        assert sides(left) == sides(right)
    if sample['axis'] == 'C':
        assert sides(left)[:2] == sides(right)[:2] and sides(left)[2] != sides(right)[2]
    if sample['axis'] == 'chain':
        assert sides(left) != sides(right)

stats = {'candidate_blocks': {'change_A': len(blocks_A), 'change_B': len(change_B), 'change_C': len(change_C),
          'same_BC': len(same_BC), 'same_B_different_core': len(same_B), 'same_effective_P': len(same_P)},
         'routes_with_documented_continuity_or_cast_problem_excluded_from_blocks': len(bad),
         'curated_pairs_by_axis_and_status': dict(Counter(row['axis'] + '/' + row['use_status'] for row in curated))}
(OUT / 'sampling-summary.json').write_text(json.dumps(stats, ensure_ascii=False, indent=2) + '\n')
print(stats)
