"""Validate the review sheets against the frozen sample and summarize the audit."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import json
import math

folder = Path(__file__).resolve().parent
load = lambda name: json.loads((folder / (name + '.json')).read_text())
sample = load('sample')
variants = load('variant-sample')
entries = {e['key']: e for e in load('entries')}
retrieval = load('retrieval')

def read_review(name, keys, statuses):
    with (folder / (name + '-review.tsv')).open() as source:
        rows = list(csv.DictReader(source, delimiter='\t'))
    review = {tuple(row[key] for key in keys): row for row in rows}
    assert len(review) == len(rows)
    assert all(None not in row and row['status'] in statuses and row['evidence'] for row in rows)
    return review

def rate(k, n):
    # Approximate Wilson interval, without a finite population correction.
    p = k / n
    z = 1.959963984540054
    denominator = 1 + z*z/n
    mid = (p + z*z/(2*n)) / denominator
    radius = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / denominator
    return {'k': k, 'n': n, 'percent': round(p*100, 2),
            'wilson95': [round((mid-radius)*100, 2), round((mid+radius)*100, 2)]}

core_review = {k: r for (k,), r in read_review('core', ['key'], 'SPU').items()}
context_review = {k: r for (k,), r in read_review('context', ['key'], 'SPU').items()}
class_review = {k: r for (k,), r in read_review('class', ['key'], 'SPU').items()}
variant_review = read_review('variant', ['id'], 'SCDU')
pair_review = {frozenset(key): row for key, row in read_review('pair', ['left', 'right'], 'ADP').items()}
assert all(len(key) == 2 for key in pair_review)
assert set(core_review) == {e['key'] for e in sample}
assert set(context_review) == {e['key'] for e in sample if e['context']}
assert set(class_review) == {k for k,e in entries.items() if e['b'] in (11, 23, 33, 40)}
assert all(core_review[k]['status'] == class_review[k]['status'] for k in core_review.keys() & class_review.keys())
assert set(variant_review) == {(str(group['id']),) for group in variants}

def pair_key(record):
    return frozenset((record['left'], record['right']))

top = retrieval['candidates']
anchors = retrieval['random_anchors']
anchor_candidates = [c for a in anchors for c in a['candidates']]
assert set(pair_review) == {pair_key(c) for c in top + anchor_candidates}
assert {a['key'] for a in anchors} == set(core_review)

core = Counter(r['status'] for r in core_review.values())
context = Counter(r['status'] for r in context_review.values())
statuses = 'UPS'
paired = Counter(core_review[k]['status'] + row['status'] for k,row in context_review.items())
variant = Counter(r['status'] for r in variant_review.values())
ranks = [(c['single_top1'] == c['b'], c['chain_top1'] == c['b']) for c in retrieval['clause_top1_probe']]
by_class = defaultdict(Counter)
random_by_class = defaultdict(Counter)
for key, row in class_review.items():
    by_class[entries[key]['b']][row['status']] += 1
for key, row in core_review.items():
    random_by_class[entries[key]['b']][row['status']] += 1

n = len(sample)
m = len(context_review)
out = {
    'random_core': dict(core),
    'random_b_covered': len(random_by_class),
    'random_by_b': dict(sorted(random_by_class.items())),
    'core_insufficient': rate(core['P'] + core['U'], n),
    'core_missing': rate(core['U'], n),
    'context_coverage': rate(m, n),
    'matched_context_insufficient': rate(context['P'] + context['U'], m),
    'matched_transitions': {a+b: paired[a+b] for a in statuses for b in statuses},
    'matched_single_sufficient': sum(paired['S'+s] for s in statuses),
    'matched_chain_sufficient': context['S'],
    'newly_sufficient': rate(paired['PS'] + paired['US'], m),
    'within_class': by_class,
    'variant_groups': variant,
    'variant_distinct_mechanisms': rate(variant['D'], len(variants)),
    'global_pair_review': Counter(pair_review[pair_key(c)]['status'] for c in top),
    'total_pair_review': Counter(row['status'] for row in pair_review.values()),
    'confirmed_pair_endpoints': sorted({key for key_pair,row in pair_review.items() if row['status']=='A' for key in key_pair}),
    'random_anchors_threshold_pass': sum(bool(a['candidates']) for a in anchors),
    'random_anchors_confirmed_near_duplicate': rate(
        sum(any(pair_review[pair_key(c)]['status']=='A' for c in a['candidates']) for a in anchors), n),
    'clause_top1_probe': {'single': sum(a for a,b in ranks), 'context': sum(b for a,b in ranks),
                          'fixed': ranks.count((False, True)), 'broken': ranks.count((True, False)), 'n': m},
}
(folder / 'results.json').write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='random_by_b'}, ensure_ascii=False, indent=2))
