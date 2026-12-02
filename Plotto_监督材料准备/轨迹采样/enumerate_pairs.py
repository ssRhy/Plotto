"""Index structural T1–T8 candidates without treating source indices as observed labels."""

from collections import Counter, defaultdict
from itertools import combinations, product
import json
from math import comb
import re

from sample_routes import OUT, PREP, effective_stage, rows


DEST = OUT / 'T1-T8候选池'
MARRIED = re.compile(r'(?<![\w-])A(?:, married\b| (?:is |already )?married to\b| (?:already )?has a wife\b)')
UNMARRIED = re.compile(r'(?<![\w-])A(?:, unmarried\b| is unmarried\b)')


def stage_key(stage):
    return json.dumps(effective_stage(stage), ensure_ascii=False, sort_keys=True)


def marriage_evidence(stage):
    matches = [(value, match.group()) for value, pattern in ((True, MARRIED), (False, UNMARRIED))
               if (match := pattern.search(stage['en']))]
    if len(matches) == 1:
        value, quote = matches[0]
        return {'value': value, 'P': stage['P'], 'source_line': stage['source'], 'quote_en': quote}
    return None


def write(name, records):
    with (DEST / f'{name}.jsonl').open('w', encoding='utf-8') as stream:
        for record in records:
            print(json.dumps(record, ensure_ascii=False, separators=(',', ':')), file=stream)


def group_by(routes, key):
    grouped = defaultdict(list)
    for route in routes:
        grouped[key(route)].append(route)
    return grouped


def pair_blocks(groups, pair_iterator, assess):
    for shared, routes in groups.items():
        count = 0
        flags = Counter()
        example = None
        for left, right in pair_iterator(routes):
            marks = assess(left, right)
            if marks is None:
                continue
            count += 1
            flags.update(marks)
            if example is None:
                example = [left['route_id'], right['route_id']]
        if count:
            yield {'shared': shared, 'pair_count': count, 'subsets': dict(flags),
                   'example_route_ids': example, 'route_ids': [r['route_id'] for r in routes]}


def alternatives(routes):
    return combinations(routes, 2)


def both_a2(left, right):
    return all(r['opening_A2_signal'] and r['opening_A2_signal']['value'] for r in (left, right))


def a_change(left, right):
    a, b = (r['core_A2_signal'] for r in (left, right))
    if a and b and a['value'] != b['value'] and left['C'] & right['C']:
        return []
    return None


def b_change(left, right):
    if left['source_B'] != right['source_B'] and left['C'] & right['C']:
        return ['both_with_opening_A2_signal'] if both_a2(left, right) else []
    return None


def c_change(left, right):
    # Distinct terminal texts with at least one distinguishing indexed outcome.
    if (left['keys'][2] != right['keys'][2] and left['C'] and right['C'] and left['C'] != right['C']):
        return ['disjoint_C_indices'] if not left['C'] & right['C'] else []
    return None


def chain_change(left, right):
    if left['keys'] == right['keys'] or not left['C'] & right['C']:
        return None
    flags = ['both_with_opening_A2_signal'] if both_a2(left, right) else []
    if left['keys'][0] != right['keys'][0] and left['keys'][1] != right['keys'][1]:
        flags.append('lead_and_core_differ')
        if both_a2(left, right):
            flags.append('lead_and_core_differ_with_A2_signals')
    return flags


def same_b_blocks(groups):
    for source_b, routes in groups.items():
        per_core = list(group_by(routes, lambda r: r['keys'][1]).values())
        count = comb(len(routes), 2) - sum(comb(len(block), 2) for block in per_core)
        if count:
            yield {'source_b': source_b, 'pair_count': count,
                   'subsets': {'distinct_core_pairs': comb(len(per_core), 2)},
                   'core_groups': [[r['route_id'] for r in block] for block in per_core]}


def same_p_blocks(occurrences):
    for matches in occurrences.values():
        by_route = Counter(r['route_id'] for r in matches)
        if len(by_route) < 2:
            continue
        count = comb(len(matches), 2) - sum(comb(n, 2) for n in by_route.values())
        same_position = sum(comb(n, 2) for n in Counter(r['position'] for r in matches).values())
        yield {'P': matches[0]['P'], 'pair_count': count,
               'subsets': {'same_position': same_position, 'different_position': count - same_position},
               'occurrences': matches}


def local_change(left, right):
    if left['keys'][1] != right['keys'][1]:
        return ['same_number_variants'] if left['core_number'] == right['core_number'] else []
    return None


def build():
    DEST.mkdir(exist_ok=True)
    pool = {row['route_id']: row['source_row_number'] for row in rows(OUT / '快速池.jsonl')}
    seen = set()
    routes_by_keys = {}
    occurrences = defaultdict(list)
    for route in rows(PREP / '第二批/routes.jsonl'):
        route_id = route['id']
        if route_id not in pool:
            continue
        seen.add(route_id)
        assert route['strict_row_numbers'] == [pool[route_id]]
        stages = route['stages']
        keys = tuple(map(stage_key, stages))
        identity = (keys, route['B'], tuple(sorted(route['C'])))
        if identity in routes_by_keys:
            routes_by_keys[identity]['other_source_rows'].append(pool[route_id])
            continue
        signals = [marriage_evidence(stage) for stage in stages[:2]]
        a2 = [s for s in signals if s]
        routes_by_keys[identity] = {'route_id': route_id, 'source_row_number': pool[route_id], 'P': route['P'],
                                    'source_B': route['B'], 'C': set(route['C']) - {15}, 'keys': keys,
                                    'core_number': stages[1]['id'], 'core_A2_signal': signals[1],
                                    'opening_A2_signal': a2[0] if a2 and len({s['value'] for s in a2}) == 1 else None,
                                    'other_source_rows': []}
        for stage, key in zip(stages, keys, strict=True):
            occurrences[key].append({'route_id': route_id, 'P': stage['P'], 'position': stage['position']})
    assert seen == pool.keys()
    routes = list(routes_by_keys.values())
    by_b = group_by(routes, lambda r: r['source_B'])
    # Avoid copying long effective texts into every block. Match evidence lives in the route catalog.
    flank = group_by(routes, lambda r: (r['keys'][0], r['keys'][2]))
    endings = group_by(routes, lambda r: (r['keys'][:2], r['source_B']))
    local_flank = group_by(routes, lambda r: (r['keys'][0], r['keys'][2], r['source_B']))

    def t2_pairs(members):
        marks = group_by(members, lambda r: r['core_A2_signal']['value'])
        return product(marks[True], marks[False])

    # Block identifiers are opaque indices. The member catalog supplies source IDs and positions.
    indexed = lambda groups: dict(enumerate(groups.values(), 1))
    groups = {
        'T1': [{'route_id': r['route_id'], 'pair_count': 1} for r in routes],
        'T2': pair_blocks(group_by([r for r in routes if r['core_A2_signal']], lambda r: r['source_B']),
                          t2_pairs, a_change),
        'T3': pair_blocks(indexed(flank), alternatives, b_change),
        'T4': pair_blocks(indexed(endings), alternatives, c_change),
        'T5': pair_blocks(by_b, alternatives, chain_change),
        'T6': same_b_blocks(by_b),
        'T7': same_p_blocks(occurrences),
        'T8': pair_blocks(indexed(local_flank), alternatives, local_change),
    }
    summary = {'input_fast_pool_records': len(pool),
               'distinct_number_sequences': len({tuple(r['P']) for r in routes}),
               'distinct_effective_route_records': len(routes), 'tasks': {}}
    write('轨迹索引', ({key: sorted(value) if key == 'C' else value
                       for key, value in r.items() if key != 'keys'} for r in routes))
    for task, items in groups.items():
        blocks = list(items)
        subset_counts = Counter()
        for block in blocks:
            subset_counts.update(block.get('subsets', {}))
        summary['tasks'][task] = {'blocks': len(blocks), 'candidates': sum(b['pair_count'] for b in blocks),
                                  'subsets': dict(subset_counts)}
        write(task, blocks)
    (DEST / '统计.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    build()
