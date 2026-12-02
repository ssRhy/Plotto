"""Publish reviewed relationships and keep the rest of the retrieval list visible."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
import json
import re

from retrieve import AUDIT, BOOK, CHAINS, OUT, corpus, old_pairs, read_rows, write_rows


RELATION = {'E': 'equivalent', 'O': 'partial_overlap', 'D': 'different_mechanism',
            'H': 'different_mechanism', 'S': 'consecutive_stages', 'U': 'undetermined'}
RECOMMENDATION = {'E': 'local_P_positive', 'H': 'local_P_hard_negative',
                  'D': 'distinct_mechanisms', 'O': 'mask_and_check_split_overlap',
                  'S': 'retain_ordered_relation', 'U': 'exclude_from_binary_supervision'}


def pair_id(left, right):
    return tuple(sorted((left, right)))


def decision(code, evidence, origin, **fields):
    return {'review_state': 'ai_reviewed', 'relation': RELATION[code], 'evidence_zh': evidence,
            'suggested_use': RECOMMENDATION[code], 'provenance': origin, **fields}


def manual_lines(name):
    return [line.strip().split('|') for line in (OUT / name).read_text().splitlines()
            if line.strip() and not line.startswith('#')]


entries = corpus()
by_key = {row['key']: row for row in entries}
assert all(row['zh'] for row in entries)
write_rows(OUT / 'conflicts.jsonl', entries)

hard_prior = {'323:332', '288:720', '332:527', '1198:1223a', '273:329', '778:1166a',
              '80b:280b', '10a:16a', '299:112', '345:555b'}
prior = {}
for row in old_pairs():
    left, right = row['left'], row['right']
    code = {'A': 'E', 'P': 'O', 'D': 'D'}[row['status']]
    if code == 'D' and f'{left}:{right}' in hard_prior:
        code = 'H'
    prior[pair_id(left, right)] = decision(code, row['evidence'], 'prior_pair_audit')

judgments = dict(prior)
for left, right, code, evidence in manual_lines('pair-judgments.txt'):
    pair = pair_id(left, right)
    assert pair not in judgments, pair
    fields = {'ordered_stages': [left, right]} if code == 'S' else {}
    judgments[pair] = decision(code, evidence, 'codex_pair_reading', **fields)

book = json.loads(BOOK.read_text())
variant_groups = {str(c['id']): c for c in book['conflicts'] if len(c['variants']) > 1}
old_group_rows = {}
for line in (AUDIT / 'variant-review.tsv').read_text().splitlines()[1:]:
    number, code, evidence = line.split('\t')
    old_group_rows[number] = {'grade': code, 'evidence_zh': evidence}

groups = []
variant_pairs = {}
for fields in manual_lines('variant-judgments.txt'):
    number, codes, summaries = fields[:3]
    note = fields[3] if len(fields) == 4 else None
    assert len(fields) in (3, 4)
    variants = variant_groups[number]['variants']
    keys = [number + variant['id'] for variant in variants]
    summaries = summaries.split('/')
    assert len(summaries) == len(keys), number
    group_pairs = []
    for (i, j), code in zip(combinations(range(len(keys)), 2), ''.join(codes.split()), strict=True):
        left, right = keys[i], keys[j]
        evidence = f'{left} 写的是{summaries[i]}。{right} 写的是{summaries[j]}。'
        ordered = [left, right] if code == 'S' else None
        row = decision(code, evidence, 'codex_variant_reading', group_note_zh=note,
                       ordered_stages=ordered)
        pair = pair_id(left, right)
        assert pair not in variant_pairs and pair not in judgments, pair
        variant_pairs[pair] = row
        group_pairs.append({'left': left, 'right': right, **row})
    groups.append({'number': int(number), 'source_B': variant_groups[number]['bClause'],
                   'variants': [{**by_key[key], 'mechanism_zh': summary}
                                for key, summary in zip(keys, summaries, strict=True)],
                   'prior_group_review': old_group_rows.get(number), 'pairs': group_pairs})

assert len(groups) == 298 and len(variant_pairs) == 540
assert {str(row['number']) for row in groups} == set(variant_groups)
judgments.update(variant_pairs)
candidate_rows = read_rows(OUT / 'candidate-index.jsonl')
candidate_ids = {pair_id(x['left'], x['right']) for x in candidate_rows}
assert len(candidate_ids) == len(candidate_rows) and set(prior) <= candidate_ids
assert set(judgments) <= candidate_ids | set(variant_pairs)


def review_record(pair, data):
    left_key, right_key = pair
    left, right = by_key[left_key], by_key[right_key]
    return {'pair_id': '__'.join(pair), 'left_key': left_key, 'right_key': right_key,
            'scope': 'same_b' if left['b'] == right['b'] else 'cross_b',
            'within_number': left['id'] == right['id'], **data,
            **judgments.get(pair, {'review_state': 'retrieved_unreviewed', 'relation': None}),
            'left': left, 'right': right}


all_rows = [review_record(pair_id(row['left'], row['right']),
                          {k: v for k, v in row.items() if k not in ('left', 'right')}) for row in candidate_rows]
all_rows.extend(review_record(pair, {'retrieval_reasons': ['within_number_enumeration']})
                for pair in variant_pairs if pair not in candidate_ids)
assert len(all_rows) == len(candidate_ids | set(variant_pairs))
reviewed = [row for row in all_rows if row['review_state'] == 'ai_reviewed']
assert all(row['review_state'] == 'ai_reviewed' for row in all_rows
           if any(reason.endswith('_threshold') for reason in row['retrieval_reasons']))

for scope in ('cross_b', 'same_b'):
    write_rows(OUT / f'{scope}_candidates.jsonl', (row for row in all_rows
               if row['scope'] == scope and pair_id(row['left_key'], row['right_key']) in candidate_ids))
write_rows(OUT / 'variant_groups.jsonl', groups)
write_rows(OUT / 'local_p_positives.jsonl', (row for row in reviewed if row['relation'] == 'equivalent'))
write_rows(OUT / 'local_p_hard_negatives.jsonl', (row for row in reviewed if row['suggested_use'] == 'local_P_hard_negative'))
write_rows(OUT / 'partial_and_undetermined.jsonl', (row for row in reviewed if row['relation'] in ('partial_overlap', 'undetermined')))
write_rows(OUT / 'consecutive_stages.jsonl', (row for row in reviewed if row['relation'] == 'consecutive_stages'))

neighbors = defaultdict(set)
for row in reviewed:
    if row['relation'] == 'equivalent':
        left, right = row['left_key'], row['right_key']
        neighbors[left].add(right)
        neighbors[right].add(left)

scope_notes = defaultdict(set)
for row in all_rows:
    left, right = row['left_key'], row['right_key']
    if row['within_number'] or row['relation'] in ('partial_overlap', 'consecutive_stages', 'undetermined') or (
            row['review_state'] == 'retrieved_unreviewed' and any(
                reason.endswith('_threshold') for reason in row['retrieval_reasons'])):
        scope_notes[left].add(right)
        scope_notes[right].add(left)

mentions = defaultdict(list)
exact_positive = []
stages = ('lead_up', 'main_conflict', 'carry_on')
for chain in read_rows(CHAINS):
    for record in chain['records']:
        assert len(record['stages']) == 3
        for index, stage in enumerate(record['stages']):
            k = stage['P']
            row = {'row_number': record['row_number'], 'chain': chain['chain'], 'position': stages[index],
                   'story_B': record['B'], 'reference': stage.get('ref'), 'effective_en': stage['en']}
            mentions[k].append(row)

for key, occurrences in mentions.items():
    plain = []
    for row in occurrences:
        ref = row['reference']
        if (ref is None or re.fullmatch(r'\d+[a-m]?(?:,\s*[a-m])*', ref)) and row['effective_en'] == by_key[key]['text']:
            plain.append(row)
    different = {}
    for row in plain:
        different.setdefault((row['position'], row['story_B']), row)
    for left, right in combinations(different.values(), 2):
        if left['position'] == right['position'] and left['story_B'] != right['story_B']:
            exact_positive.append({'P': by_key[key], 'left_context': left, 'right_context': right,
                                   'suggested_use': 'same_source_text_in_different_contexts',
                                   'review_state': 'source_identity_verified'})
            break

families = []
visited = set()
for start in by_key:
    if start in visited:
        continue
    todo = [start]
    members = set()
    while todo:
        key = todo.pop()
        if key in members:
            continue
        members.add(key)
        todo.extend(neighbors[key] - members)
    visited.update(members)
    if len(members) < 2:
        continue
    ordered = sorted(members)
    evidence = [pair_id(left, right) for left, right in combinations(ordered, 2)
                if judgments.get(pair_id(left, right), {}).get('relation') == 'equivalent']
    conflicts = [pair_id(left, right) for left, right in combinations(ordered, 2)
                 if judgments.get(pair_id(left, right), {}).get('relation') in
                 ('different_mechanism', 'consecutive_stages')]
    related = sorted(set().union(*(scope_notes[k] for k in members)) - members)
    risky_records = sorted({row['row_number'] for k in members | set(related) for row in mentions[k]})
    families.append({'family_id': 'p_' + sha256('|'.join(ordered).encode()).hexdigest()[:12],
                     'members': ordered, 'source_Bs': sorted({by_key[k]['b'] for k in members}),
                     'review_state': 'inconsistent_requires_review' if conflicts else 'ai_reviewed_family_candidate',
                     'direct_equivalent_pairs': evidence, 'conflicting_pairs': conflicts,
                     'check_isolation_with': related, 'strict_record_ids_to_check_all_positions': risky_records})

write_rows(OUT / 'same_P_different_story_B.jsonl', exact_positive)
write_rows(OUT / 'semantic_families.jsonl', families)
assert any(set(row['members']) == {'3b', '16a'} for row in families)
assert all(row['left_context']['row_number'] != row['right_context']['row_number'] for row in exact_positive)

strata = defaultdict(list)
for row in reviewed:
    strata[(row['scope'], row['relation'])].append(row)
queue = []
for (scope, relation), rows in sorted(strata.items()):
    ordered = sorted(rows, key=lambda row: sha256(('plotto-phase1-review/' + row['pair_id']).encode()).hexdigest())
    selected = ordered if relation in ('equivalent', 'consecutive_stages') else ordered[:max(1, (len(rows) + 9) // 10)]
    queue.extend({**row, 'human_review': None} for row in selected)
write_rows(OUT / 'human_review_queue.jsonl', queue)

candidate_stats = defaultdict(Counter)
for row in all_rows:
    if pair_id(row['left_key'], row['right_key']) in candidate_ids:
        candidate_stats[row['scope']][row['review_state']] += 1
statistics = {'variants': len(entries), 'variant_groups': len(groups), 'within_number_pairs': len(variant_pairs),
              'translation_status': Counter(row['translation_status'] for row in entries),
              'threshold_candidate_count': Counter(row['scope'] for row in candidate_rows
                                                   if any(key.endswith('_threshold') for key in row['retrieval_reasons'])),
              'candidate_review_coverage': candidate_stats, 'reused_previous_pair_reviews': len(prior),
              'pair_review_provenance': Counter(row['provenance'] for row in reviewed),
              'relation_counts': Counter(row['relation'] for row in reviewed),
              'within_number_relation_counts': Counter(row['relation'] for row in variant_pairs.values()),
              'hard_negatives': sum(row['suggested_use'] == 'local_P_hard_negative' for row in reviewed),
              'semantic_families': len(families), 'cross_B_families': sum(len(r['source_Bs']) > 1 for r in families),
              'family_conflicts': sum(bool(r['conflicting_pairs']) for r in families),
              'same_P_different_story_B_examples': len(exact_positive), 'human_review_queue': len(queue),
              'human_confirmed': 0}
(OUT / 'phase1-summary.json').write_text(json.dumps(statistics, ensure_ascii=False, indent=2) + '\n')
print(json.dumps(statistics, ensure_ascii=False, indent=2))
