"""Export B evidence from the old reviews and the current screening and reading passes."""
from collections import Counter, defaultdict
import csv
from functools import lru_cache
import json
from pathlib import Path
import re


OUT = Path(__file__).resolve().parent
ROOT = OUT.parent.parent
AUDIT = ROOT / 'Plotto_B系统审计'


def jsonl(path):
    with path.open() as stream:
        yield from (json.loads(line) for line in stream)


def write(path, rows):
    temporary = path.with_suffix('.tmp')
    with temporary.open('w') as stream:
        for row in rows:
            print(json.dumps(row, ensure_ascii=False), file=stream)
    temporary.replace(path)


def tsv(path):
    with path.open() as stream:
        yield from csv.DictReader(stream, delimiter='\t')


def load_rubric():
    rubric = {}
    for row in tsv(OUT / 'b-rubric.tsv'):
        tests = row['cue_patterns'].split(';')
        titles = row['conditions_zh'].split('｜')
        rubric[int(row['B'])] = [(title, re.compile(r'\b(?:' + test + r')\b', re.I))
                                for title, test in zip(titles, tests, strict=True)]
    assert set(rubric) == set(range(1, 62))
    return rubric


RUBRIC = load_rubric()
GRADES = {'S': 'sufficient', 'P': 'partial', 'U': 'insufficient'}


@lru_cache(maxsize=None)
def cues(B, text):
    result = []
    for i, (_, pattern) in enumerate(RUBRIC[B], 1):
        for match in list(pattern.finditer(text))[:3]:
            result.append({'condition': i, 'start': match.start(), 'end': match.end(), 'quote_en': match[0]})
    return result


def statuses(B, codes):
    return [{'condition': i, 'condition_zh': label, 'finding': code} for i, ((label, _), code) in
            enumerate(zip(RUBRIC[B], codes, strict=True), 1)]


def manual_statuses(B, marks):
    findings = {'+': 'supported', '-': 'missing_or_unestablished', '!': 'contradicted', '?': 'unclear'}
    return statuses(B, [findings[mark] for mark in marks])


def new_reviews(filename):
    path = OUT / filename
    if path.exists():
        yield from (line.split('|', 3) for line in path.read_text().splitlines()
                    if line.strip() and not line.startswith('#'))


def export_evidence():
    entries = {e['key']: e for e in jsonl(OUT.parent / 'conflicts.jsonl')}
    definition = {x['id']: x['text'] for x in json.loads((ROOT / 'Plotto/data/plotto-mf.json').read_text())['clauses']['b']}
    old_core = defaultdict(list)
    for filename in ('core-review.tsv', 'class-review.tsv'):
        for previous in tsv(AUDIT / filename):
            old_core[previous['key']].append({'review_source': filename, **previous})
    assert len(old_core) == 156

    assessments = {}
    for key, grade, marks, why in new_reviews('core-judgments.txt'):
        assert key in entries and key not in assessments
        assessments[key] = (grade, marks, why)

    cores = {}
    for key, entry in entries.items():
        B = entry['b']
        existing = old_core.get(key, [])
        hits = cues(B, entry['text'])
        present = {item['condition'] for item in hits}
        review = {'review_state': 'automated_cues_only', 'grade': None, 'reason_zh': None,
                  'conditions': statuses(B, ['unreviewed'] * len(RUBRIC[B]))}
        if existing:
            grades = {item['status'] for item in existing}
            assert len(grades) == 1, (key, grades)
            grade, = grades
            review = {'review_state': 'reused_ai_close_reading', 'grade': GRADES[grade],
                      'reason_zh': existing[0]['evidence'],
                      'conditions': statuses(B, ['supported' if grade == 'S' else 'not_individually_coded'] * len(RUBRIC[B]))}
        if key in assessments:
            grade, marks, why = assessments[key]
            review = {'review_state': 'new_ai_close_reading', 'grade': GRADES[grade], 'reason_zh': why,
                      'conditions': manual_statuses(B, marks)}
            assert grade != 'S' or set(marks) == {'+'}, key
        cores[key] = {'P': key, 'source_B': B, 'source_B_definition_en': definition[B],
                      'source_line': entry['line'], 'en': entry['text'], 'zh': entry['zh'],
                      'translation_status': entry['translation_status'], **review,
                      'previous_reviews': existing, 'automated_cues': hits,
                      'conditions_without_automated_cue': [i for i in range(1, len(RUBRIC[B])+1) if i not in present]}
    write(OUT / 'core_B_evidence.jsonl', cores.values())
    supported_cores = [row for row in cores.values() if row['grade'] == 'sufficient']
    write(OUT / 'core_B_supported_candidates.jsonl', supported_cores)

    published_map = {row['row_number']: row['route_ids'] for row in jsonl(OUT / 'published_route_map.jsonl')}
    previously_sampled = {x['key']: x['context']['record'] for x in json.loads((AUDIT / 'sample.json').read_text()) if x['context']}
    old_chain = {}
    for item in tsv(AUDIT / 'context-review.tsv'):
        route, = published_map[previously_sampled[item['key']]]
        old_chain[route] = item
    assert len(old_chain) == 80
    chain_assessments = {}
    for key, grade, marks, why in new_reviews('chain-judgments.txt'):
        assert key not in chain_assessments
        chain_assessments[key] = (grade, marks, why)

    totals = Counter()
    core_targets = set()
    missing_gain = []
    pending_priority = []
    checked_ids = set()
    supported_routes = []
    reviewed_route_grades = Counter()

    def chain_rows():
        for chain in jsonl(OUT / 'routes.jsonl'):
            totals['indexed_routes'] += 1
            key, B = chain['core'], chain['B']
            current = cores[key]
            condition_count = len(RUBRIC[B])
            core_hits = {x['condition'] for x in current['automated_cues']}
            to_check = {c['condition'] for c in current['conditions'] if c['finding'] in (
                'missing_or_unestablished', 'contradicted', 'unclear')}
            added_hits = {i: [] for i in range(1, condition_count + 1) if i not in core_hits or i in to_check}
            for stage_index, stage in enumerate(chain['stages']):
                if stage['position'] == 'main_conflict':
                    continue
                for hit in cues(B, stage['en']):
                    condition = hit['condition']
                    if condition in added_hits:
                        added_hits[condition].append({'P': stage['P'], 'stage_index': stage_index, **hit})
            added = [i for i, stage_hits in added_hits.items() if stage_hits]
            unmatched = [i for i, stage_hits in added_hits.items() if not stage_hits]
            review = {'review_state': 'automated_cues_only', 'grade': None, 'reason_zh': None,
                      'conditions': statuses(B, ['unreviewed'] * condition_count)}
            if chain['id'] in old_chain:
                old = old_chain[chain['id']]
                review = {'review_state': 'reused_ai_close_reading', 'grade': GRADES[old['status']],
                          'reason_zh': old['evidence'], 'conditions': statuses(B, [
                              'supported' if old['status'] == 'S' else 'not_individually_coded'] * condition_count)}
            if chain['id'] in chain_assessments:
                checked_ids.add(chain['id'])
                grade, marks, why = chain_assessments[chain['id']]
                review = {'review_state': 'new_ai_close_reading', 'grade': GRADES[grade], 'reason_zh': why,
                          'conditions': manual_statuses(B, marks), 'prior_review': old_chain.get(chain['id'])}
                assert grade != 'S' or set(marks) == {'+'}, chain['id']
            if chain['original_reference'] and current['grade'] in ('partial', 'insufficient'):
                totals['priority_original_routes'] += 1
                core_targets.add(key)
                if review['grade']:
                    totals['priority_routes_close_read'] += 1
                else:
                    pending_priority.append({'route_id': chain['id'], 'P': chain['P'], 'core': key, 'source_B': B,
                        'strict_row_numbers': chain['strict_row_numbers'], 'core_grade': current['grade'],
                        'core_reason_zh': current['reason_zh'], 'core_conditions_to_check': sorted(to_check),
                        'related_neighbor_stage_cues': added, 'review_state': 'pending_close_reading'})
            if review['grade'] == 'sufficient' and current['grade'] in ('partial', 'insufficient'):
                missing_gain.append(chain['id'])
            totals[review['review_state']] += 1
            if review['grade']:
                reviewed_route_grades[review['grade']] += 1
            if review['grade'] == 'sufficient' and chain['original_reference']:
                supported_routes.append({'route_id': chain['id'], 'P': chain['P'], 'core': key, 'source_B': B,
                   'review_scope': 'outline', 'evidence_zh': review['reason_zh'], 'engine_exact_text': chain['engine_exact_text'],
                   'strict_row_numbers': chain['strict_row_numbers'], 'stages': chain['stages'],
                   'existing_continuity_checks': chain['existing_continuity_checks']})
            missing = [c['condition_zh'] for c in review['conditions']
                       if c['finding'] == 'missing_or_unestablished']
            conflicts = [c['condition_zh'] for c in review['conditions'] if c['finding'] == 'contradicted']
            yield {'route_id': chain['id'], 'P': chain['P'], 'core': key, 'source_B': B,
                   'core_grade': current['grade'], **review, 'new_automated_cue_conditions': added,
                   'new_cue_quotes_by_condition': {i: added_hits[i] for i in added},
                   'no_automated_cue_in_chain': unmatched,
                   'conditions_to_establish_in_adaptation': missing,
                   'source_conflicts_to_resolve_in_adaptation': conflicts,
                   'prior_row_numbers': chain['prior_row_numbers']}

    write(OUT / 'route_B_evidence.jsonl', chain_rows())
    assert checked_ids == set(chain_assessments), set(chain_assessments) - checked_ids
    pending_priority.sort(key=lambda row: (not row['strict_row_numbers'],
                          -len(row['related_neighbor_stage_cues']), row['core'], row['route_id']))
    write(OUT / 'B_priority_review_queue.jsonl', pending_priority)
    write(OUT / 'route_B_supported_candidates.jsonl', supported_routes)
    assert totals['indexed_routes'] > len(old_chain)
    report = {'cores': len(cores), 'old_core_coverage': len(old_core),
              'core_review_state': dict(Counter(r['review_state'] for r in cores.values())),
              'core_grade': dict(Counter(r['grade'] or 'ungraded' for r in cores.values())),
              'B_categories_with_close_reading': len({r['source_B'] for r in cores.values() if r['grade']}),
              'route_review': dict(totals), 'priority_cores_with_routes': len(core_targets),
              'route_close_read_grade': dict(reviewed_route_grades),
              'original_route_supported_candidates': len(supported_routes),
              'directly_reviewed_routes_improving_B_support': missing_gain}
    (OUT / 'B-summary.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print({k: v for k, v in report.items() if k != 'directly_reviewed_routes_improving_B_support'})


if __name__ == '__main__':
    export_evidence()
