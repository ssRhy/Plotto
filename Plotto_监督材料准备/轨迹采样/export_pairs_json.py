"""Expand the T1–T8 candidate blocks into one JSON object per combination."""

import gzip
from itertools import combinations, product
import json

from enumerate_pairs import (
    DEST, a_change, b_change, c_change, chain_change, local_change, stage_key,
)
from sample_routes import OUT, PREP, rows


EXPORT = OUT / '全部组合JSON'
ASSESS = {'T2': a_change, 'T3': b_change, 'T4': c_change,
          'T5': chain_change, 'T8': local_change}
COMPRESSED = {'T5', 'T6', 'T7'}


def write_array(name, records, expected):
    path = EXPORT / name
    temp = path.with_name(path.name + '.tmp')
    stream = (gzip.open(temp, 'wt', encoding='utf-8', compresslevel=3) if name.endswith('.gz')
              else temp.open('w', encoding='utf-8'))
    count = 0
    with stream:
        stream.write('[\n')
        for count, record in enumerate(records, 1):
            if count > 1:
                stream.write(',\n')
            stream.write(json.dumps(record, ensure_ascii=False, separators=(',', ':')))
        stream.write('\n]\n')
    assert count == expected, (name, count, expected)
    temp.replace(path)
    print(f'{name}: {count:,}', flush=True)
    return path.stat().st_size


def pair_record(left, right):
    return {'left_row': left['source_row_number'], 'right_row': right['source_row_number']}


def expand(task, blocks, lookup):
    for block in blocks:
        produced = 0
        if task == 'T1':
            route = lookup[block['route_id']]
            yield pair_record(route, route)
            produced = 1
        elif task == 'T6':
            for a, b in combinations(block['core_groups'], 2):
                for left, right in product(a, b):
                    yield {**pair_record(lookup[left], lookup[right]), 'source_B': block['source_b']}
                    produced += 1
        elif task == 'T7':
            for left, right in combinations(block['occurrences'], 2):
                a, b = left['route_id'], right['route_id']
                if a != b:
                    yield {**pair_record(lookup[a], lookup[b]), 'P': block['P'],
                           'left_position': left['position'], 'right_position': right['position']}
                    produced += 1
        else:
            for left, right in combinations([lookup[rid] for rid in block['route_ids']], 2):
                flags = ASSESS[task](left, right)
                if flags is None:
                    continue
                if task == 'T2' and not left['core_A2_signal']['value']:
                    left, right = right, left
                record = pair_record(left, right)
                if task in ('T2', 'T3', 'T5'):
                    record['shared_C_indices'] = sorted(left['C'] & right['C'])
                if task == 'T2':
                    record['left_A2_signal'] = True
                    record['right_A2_signal'] = False
                if task == 'T4':
                    record['left_C_indices'] = sorted(left['C'])
                    record['right_C_indices'] = sorted(right['C'])
                if flags:
                    record['flags'] = flags
                yield record
                produced += 1
        assert produced == block['pair_count'], (task, produced, block['pair_count'])


def export():
    EXPORT.mkdir(exist_ok=True)
    summary = json.loads((DEST / '统计.json').read_text(encoding='utf-8'))
    index = rows(DEST / '轨迹索引.jsonl')
    lookup = {r['route_id']: {**r, 'C': set(r['C'])} for r in index}
    catalog = []
    for route in rows(PREP / '第二批/routes.jsonl'):
        rid = route['id']
        if rid in lookup:
            item = lookup[rid]
            assert route['strict_row_numbers'] == [item['source_row_number']], rid
            item['keys'] = tuple(map(stage_key, route['stages']))
            catalog.append({**route, 'source_row_number': item['source_row_number']})
    assert len(catalog) == len(lookup) == summary['distinct_effective_route_records']
    assert len({r['source_row_number'] for r in catalog}) == len(catalog)
    write_array('轨迹索引.json', index, len(index))
    write_array('轨迹中英原文.json.gz', catalog, len(catalog))
    reviewed = rows(OUT / '本轮对照轨迹.jsonl')
    write_array('已审阅样例.json', reviewed, len(reviewed))

    files = {}
    for task, stats in summary['tasks'].items():
        name = f'{task}.json.gz' if task in COMPRESSED else f'{task}.json'
        count = stats['candidates']
        size = write_array(name, expand(task, rows(DEST / f'{task}.jsonl'), lookup), count)
        files[task] = {'file': name, 'count': count, 'bytes': size,
                       'compression': 'gzip' if task in COMPRESSED else None,
                       'unit': 'trajectory_for_two_surface_realizations' if task == 'T1' else
                               'target_occurrence_pair' if task == 'T7' else 'trajectory_pair',
                       'status': 'structural_candidate'}
    manifest = {
        'input_strict_reference_records': 9385,
        'eligible_effective_reference_records': len(catalog),
        'eligible_number_sequences': summary['distinct_number_sequences'],
        'total_combination_records': sum(f['count'] for f in files.values()),
        'tasks': files,
        'trajectory_index': '轨迹索引.json',
        'trajectory_full_text': '轨迹中英原文.json.gz',
        'reviewed_examples': '已审阅样例.json',
        'join': {'left_row': 'source_row_number', 'right_row': 'source_row_number'},
        'fields_zh': {
            'left_row/right_row': '两端的原书引用记录号，可在轨迹索引和中英原文中回查。',
            'shared_C_indices': '末段共同索引，排除通用 C15。成文 C 需另行核验。',
            'left_C_indices/right_C_indices': '两端各自的具体结局索引。',
            'left_A2_signal/right_A2_signal': '主人公已婚属性的正反原文线索。',
            'source_B': '核心的原书来源类别。',
            'P/left_position/right_position': '共享 P 及其在两条轨迹各自的位置。',
            'flags': '检索命中的候选子集。字段省略时没有命中所列子集。',
        },
        'scope_notes_zh': {
            'T1': '两端同轨迹，表面维度可用人名、人称、时代、背景、题材和风格。',
            'T2': '本批枚举 A2 已婚属性的正反证据。',
            'T3': '保留前后有效阶段，核心来源 B 改变，共同 C 存在。',
            'T4': '保留前置、核心及来源 B，末段有效文本和 C 索引有别。',
            'T5': '按共同来源 B 和 C 索引初筛。实际 ABC 需核验。',
            'T6': '同来源 B 异核心。局部 b 是否相同需逐对核验。',
            'T7': '按共享有效 P 的出现位置计数，同一轨迹对可出现多次。',
            'T8': '保留前后有效阶段及来源 B，改变核心。机制差异需逐对核验。',
        },
    }
    (EXPORT / '索引.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n',
                                     encoding='utf-8')


if __name__ == '__main__':
    export()
