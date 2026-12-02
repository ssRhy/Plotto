"""Resolve reviewed P family boundaries and B contrasts against the published route index."""
from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path
import re


OUT = Path(__file__).resolve().parent
PREP = OUT.parent
PHASE2 = PREP / '第二批'


def rows(path):
    with path.open() as stream:
        yield from (json.loads(line) for line in stream)


def write(name, values):
    destination = OUT / (name + '.jsonl')
    temporary = destination.with_suffix('.tmp')
    with temporary.open('w') as stream:
        for row in values:
            print(json.dumps(row, ensure_ascii=False), file=stream)
    temporary.replace(destination)


def sig(stage):
    return (stage['P'], stage['en'], tuple(stage.get('notes', [])))


def stages_by_position(route, name):
    return tuple(sig(stage) for stage in route['stages'] if stage['position'] == name)


def is_exact(stage, entry):
    return stage['en'] == entry['text'] and not any(stage.get(name) for name in ('operations', 'notes', 'section', 'option_numbers'))


def snapshot(route):
    return {key: route[key] for key in ('id', 'P', 'core', 'B', 'C', 'stages', 'strict_row_numbers', 'engine_exact_text')}


entries = {row['key']: row for row in rows(PREP / 'conflicts.jsonl')}
catalog = {row['id']: row for row in rows(PHASE2 / 'routes.jsonl')}
families = {row['family_id']: row for row in rows(PREP / 'semantic_families.jsonl')}
old_core = {row['P']: row for row in rows(PHASE2 / 'core_B_evidence.jsonl')}
old_routes = {row['route_id']: row for row in rows(PHASE2 / 'route_B_evidence.jsonl') if row['grade']}
family_inputs = json.loads((OUT / 'family-decisions.json').read_text())
contrast_inputs = json.loads((OUT / 'B-decisions.json').read_text())

candidate_neighbors = defaultdict(list)
for name in ('same_b', 'cross_b'):
    for candidate in rows(PREP / f'{name}_candidates.jsonl'):
        for focal, neighbor in (('left_key', 'right_key'), ('right_key', 'left_key')):
            candidate_neighbors[candidate[focal]].append((candidate[neighbor], {
                key: candidate[key] for key in ('pair_id', 'scope', 'review_state', 'relation', 'tfidf', 'embedding')}))

by_P = defaultdict(list)
effective_texts = defaultdict(set)
for item in rows(PHASE2 / 'routes_by_P.jsonl'):
    for route_id, index, position in item['appearances']:
        stage = catalog[route_id]['stages'][index]
        assert (stage['P'], stage['position']) == (item['P'], position)
        by_P[item['P']].append((route_id, index, position))
        effective_texts[item['P']].add(stage['en'])
assert len(catalog) == 25916 and len(by_P) == 1852
assert sum(map(len, by_P.values())) == sum(len(route['stages']) for route in catalog.values())

# Scan effective excerpts as well, since the phase-1 retrieval used full source conflicts.
def bigrams(text):
    tokens = re.findall(r"[\w'-]+", text.lower())
    return len(tokens), Counter(zip(tokens, tokens[1:]))


source_text_pairs = {key: [(en, *bigrams(en)) for en in values | {entries[key]['text']}]
                     for key, values in effective_texts.items()}


def excerpt_hits(members):
    hits = []
    for member in members:
        for other, alternatives in source_text_pairs.items():
            if other in members:
                continue
            best = None
            for en, n, counts in source_text_pairs[member]:
                for other_en, size, other_counts in alternatives:
                    low, high = sorted((n, size))
                    if low < 9 or low / high < 0.5:
                        continue
                    score = sum((counts & other_counts).values()) / (low - 1)
                    if score >= 0.73 and (best is None or score > best[0]):
                        best = (score, en, other_en)
            if best:
                hits.append({'P': member, 'other_P': other, 'containment': round(best[0], 4),
                             'effective_en': best[1], 'other_effective_en': best[2]})
    return hits


linked_routes = defaultdict(list)
family_outputs = []
neighborhood_reviews = []
for decision in family_inputs:
    family = families[decision['family_id']]
    assert not family['conflicting_pairs']
    members = family['members']
    member_set = set(members)
    observed_candidates = defaultdict(list)
    for member in members:
        for other, candidate in candidate_neighbors[member]:
            if other not in member_set:
                observed_candidates[other].append({'family_member': member, **candidate})
    assert set(observed_candidates) == set(decision['neighbors']), (decision['family_id'], set(observed_candidates) ^ set(decision['neighbors']))
    reuse_hits = excerpt_hits(members)
    protected = {member: {'type': 'target_family_member', 'reason_zh': decision['mechanism_zh']} for member in members}
    for other, candidates in sorted(observed_candidates.items()):
        mechanism, reason = decision['neighbors'][other]
        embargo = mechanism in ('precursor_overlap', 'inverse_overlap', 'shared_scene_distinct')
        neighborhood_reviews.append({'family_id': family['family_id'], 'other_P': other,
            'relation_to_family': mechanism, 'reason_zh': reason, 'review_state': 'ai_reviewed',
            'exclude_from_training': embargo or other in decision['extra_isolation'] or entries[other]['id'] in
            {entries[member]['id'] for member in members}, 'source_pairs': candidates,
            'en': entries[other]['text'], 'source_line': entries[other]['line']})
        if embargo:
            protected[other] = {'type': 'reviewed_neighbor', 'reason_zh': reason}
    target_numbers = {entries[member]['id'] for member in members}
    for other, entry in entries.items():
        if entry['id'] in target_numbers and other not in protected:
            protected[other] = {'type': 'same_number_embargo', 'reason_zh': '相同数字原书编号，保留为隔离约束。'}
    for other, reason in decision['extra_isolation'].items():
        assert other not in member_set
        protected[other] = {'type': 'reviewed_contextual_overlap', 'reason_zh': reason}
    assert all(hit['other_P'] in protected for hit in reuse_hits), reuse_hits

    exact_routes = set()
    member_position_counts = Counter()
    touched_routes = set()
    for P, protection in protected.items():
        for route_id, index, position in by_P[P]:
            stage = catalog[route_id]['stages'][index]
            exact = P in member_set and is_exact(stage, entries[P])
            linked_routes[route_id].append({'family_id': family['family_id'], 'proposed_split': decision['split'],
                                       'P': P, 'index': index, 'position': position, 'exact_target_text': exact,
                                       **protection})
            touched_routes.add(route_id)
            if P in member_set:
                member_position_counts[position] += 1
            if exact and catalog[route_id]['strict_row_numbers']:
                exact_routes.add(route_id)

    checks = []
    for example in decision['example_chains']:
        matching = [catalog[rid] for rid in sorted(exact_routes) if catalog[rid]['P'] == example['chain'] and
                    catalog[rid]['core'] == example['P']]
        assert len(matching) == 1, example
        checks.append({**example, 'route': snapshot(matching[0])})
    family_outputs.append({'family_id': family['family_id'], 'split': decision['split'],
        'name_zh': decision['name_zh'], 'mechanism_zh': decision['mechanism_zh'], 'known_B': decision['known_B'],
        'members': [{'P': member, 'source_B': entries[member]['b'], 'core_B_grade': old_core[member]['grade'],
                     'source_line': entries[member]['line']} for member in members],
        'direct_equivalent_pairs': family['direct_equivalent_pairs'], 'neighbors_reviewed': len(observed_candidates),
        'direct_candidate_pairs_reviewed': len({candidate['pair_id'] for hits in observed_candidates.values() for candidate in hits}),
        'excerpt_hits_outside_family': reuse_hits, 'protected_P': protected, 'affected_route_count': len(touched_routes),
        'exact_effective_target_in_strict_route_count': len(exact_routes),
        'all_member_occurrences_by_position': dict(member_position_counts), 'examples': checks,
        'status': 'proposed_pending_human_confirmation'})

excluded_ids = set(linked_routes)
heldout_rows = []
assignment_counts = Counter()
for route in catalog.values():
    route_id = route['id']
    evidence = linked_routes.get(route_id, [])
    partitions = {row['proposed_split'] for row in evidence}
    if len(partitions) > 1:
        assignment = 'quarantine_cross_partition'
    elif route['strict_row_numbers'] and any(row['exact_target_text'] for row in evidence):
        assignment, = partitions
    elif partitions:
        assignment = 'quarantine_related_only'
    else:
        assignment = 'available_outside_pilot_embargo'
    assignment_counts[assignment] += 1
    if evidence:
        heldout_rows.append({'route_id': route_id, 'P': route['P'], 'source_B': route['B'],
                             'strict_row_numbers': route['strict_row_numbers'], 'assignment': assignment,
                             'reasons': evidence})

protected_P = {P for family in family_outputs for P in family['protected_P']}
available = [route for route in catalog.values() if route['strict_row_numbers'] and route['id'] not in excluded_ids]
assert all(not protected_P.intersection(route['P']) for route in available)
proposed_assignments = {r['route_id']: r['assignment'] for r in heldout_rows}
for family in family_outputs:
    assert all(proposed_assignments[example['route']['id']] == family['split'] for example in family['examples'])

manual_anchors = [
    ('r_ddbefab684c4c89b143c', '250 写起初避开女性，272 明写立誓禁爱后仍爱上 B，55 写仍有禁爱誓言并懊悔。义务来源为誓愿，全链保持。'),
    ('r_a96e45f0a7502d19b4b7', '前置换角后原配为 B-3。279 写未婚 B 爱上 A 并因既有婚姻内疚而离开，321a 写 A 接受她拒绝，主冲突明确。'),
]
anchor_refs = dict(manual_anchors)
anchors = []
known_b_ids = {B for family in family_outputs for B in family['known_B']}
for route in available:
    previous = old_routes.get(route['id'], {})
    if route['B'] in known_b_ids and (previous.get('grade') == 'sufficient' or route['id'] in anchor_refs):
        anchors.append({'route': snapshot(route), 'reason_zh': anchor_refs.get(route['id'], previous.get('reason_zh')),
                        'review_state': 'ai_reviewed_same_B_different_P_anchor'})
assert {row['route']['B'] for row in anchors} == known_b_ids

phase2_pairs = list(rows(PHASE2 / 'curated_abc_pairs.jsonl'))
pilot = []
for pair in phase2_pairs:
    if pair['use_status'] != 'source_supported_outline_pair':
        continue
    assert pair['axis'] in ('C', 'chain')
    assert all(pair[side]['route_id'] not in excluded_ids for side in ('left', 'right'))
    pilot.append({**pair, 'pilot_stage': 'source_supported_outline', 'pair_partition_group': 'B23-marriage-core-and-outcome'})
assert len(pilot) == 4

eligible_block_pairs = defaultdict(set)
for block in rows(PHASE2 / 'change_B_blocks.jsonl'):
    for left, right in combinations(block['candidates'], 2):
        if left['B'] != right['B']:
            eligible_block_pairs[frozenset((left['route_id'], right['route_id']))].add(block['C_index'])

reviewed_B_pairs = []
core_evidence = {}
route_evidence = {route_id: {'route_id': route_id, 'P': catalog[route_id]['P'],
    'B': catalog[route_id]['B'], 'grade': 'sufficient', 'reason_zh': reason,
    'previous_grade': old_routes.get(route_id, {}).get('grade'), 'purpose': 'known_B_other_P_anchor'}
    for route_id, reason in manual_anchors}
for note in contrast_inputs:
    left, right = (catalog[note[side]] for side in ('left', 'right'))
    assert left['B'] != right['B'] and left['strict_row_numbers'] and right['strict_row_numbers']
    assert all(stages_by_position(left, pos) == stages_by_position(right, pos) for pos in ('lead_up', 'carry_on'))
    assert note['C'] in eligible_block_pairs[frozenset((left['id'], right['id']))]
    assert left['id'] not in excluded_ids and right['id'] not in excluded_ids
    for side, route in (('left', left), ('right', right)):
        evidence = note[side + '_B_evidence']
        assert (evidence['B'], evidence['P']) == (route['B'], route['core'])
        previous = old_core[route['core']]
        core_evidence[route['core']] = {'P': route['core'], 'B': route['B'], 'grade': evidence['core_grade'],
            'previous_grade': previous['grade'], 'source_line': previous['source_line'], 'en': previous['en'],
            'reason_zh': evidence['reason_zh']}
        route_evidence[route['id']] = {'route_id': route['id'], 'P': route['P'], 'B': route['B'],
            'grade': evidence['outline_grade'], 'previous_grade': old_routes.get(route['id'], {}).get('grade'),
            'reason_zh': evidence['reason_zh'], 'conditions_zh': note['conditions_zh'], 'purpose': note['id']}
    row = {**note, 'left': snapshot(left), 'right': snapshot(right), 'human_confirmation': None}
    reviewed_B_pairs.append(row)
    if note['use_status'] in ('outline_pilot_needs_small_bridge', 'outline_pilot_needs_shared_C_check'):
        pilot.append({**row, 'axis': 'B', 'pilot_stage': 'conditional_outline_pilot'})

write('holdout_families', family_outputs)
write('holdout_neighbor_reviews', neighborhood_reviews)
write('holdout_route_manifest', heldout_rows)
write('available_strict_routes_outside_embargo', ({'route_id': r['id'], 'P': r['P'],
      'strict_row_numbers': r['strict_row_numbers']} for r in available))
write('known_B_training_anchors', anchors)
write('pilot_core_B_reviews', core_evidence.values())
write('pilot_route_B_reviews', route_evidence.values())
write('reviewed_B_contrasts', reviewed_B_pairs)
write('pilot_outline_pairs', pilot)
write('human_review_queue', [
    *({'item_type': 'holdout_family', 'id': x['family_id'], 'proposed_split': x['split'],
       'P': [m['P'] for m in x['members']], 'all_protected_P': list(x['protected_P']),
       'example_route_ids': [example['route']['id'] for example in x['examples']],
       'review_focus_zh': x['mechanism_zh'], 'decision': None} for x in family_outputs),
    *({'item_type': 'relevant_neighbor', 'id': x['family_id'] + ':' + x['other_P'], 'P': x['other_P'],
       'review_focus_zh': x['reason_zh'], 'decision': None} for x in neighborhood_reviews if x['exclude_from_training']),
    *({'item_type': 'outline_pair', 'id': x['id'], 'review_focus_zh': x.get('review_note_zh', x.get('conditions_zh')),
       'decision': None} for x in pilot),
])

stats = {'families_proposed': len(family_outputs), 'neighbors_reviewed': len(neighborhood_reviews),
    'direct_candidate_pairs_reviewed': sum(x['direct_candidate_pairs_reviewed'] for x in family_outputs),
    'protected_P': len(protected_P), 'scanned_routes': len(catalog), 'route_assignments': dict(assignment_counts),
    'strict_routes_excluded': sum(bool(catalog[id]['strict_row_numbers']) for id in excluded_ids),
    'strict_routes_available_outside_embargo': len(available),
    'known_B_anchors': dict(Counter(x['route']['B'] for x in anchors)),
    'core_B_reviews_in_pilot': len(core_evidence),
    'core_B_reviews_not_previously_graded': sum(x['previous_grade'] is None for x in core_evidence.values()),
    'route_B_reviews_in_pilot': len(route_evidence),
    'route_B_reviews_not_previously_graded': sum(x['previous_grade'] is None for x in route_evidence.values()),
    'reviewed_B_contrasts': dict(Counter(x['use_status'] for x in reviewed_B_pairs)),
    'pilot_pairs': dict(Counter(x['axis'] for x in pilot)), 'human_confirmed': 0}
(OUT / 'summary.json').write_text(json.dumps(stats, ensure_ascii=False, indent=2) + '\n')
print(stats)
