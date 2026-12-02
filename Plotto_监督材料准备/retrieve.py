"""Freeze the complete Conflict corpus and retrieve both types of candidates."""
import argparse
import ast
import csv
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
from time import monotonic
import unicodedata

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer


OUT = Path(__file__).resolve().parent
ROOT = OUT.parent
AUDIT = ROOT / 'Plotto_B系统审计'
SOURCE = ROOT / 'Plotto/plotto.txt'
BOOK = ROOT / 'Plotto/data/plotto-mf.json'
CHAINS = ROOT / 'plotto-all-relations/Plotto_9369条原书引用情节链_中英对照.jsonl'


def read_rows(path):
    with path.open() as stream:
        return [json.loads(line) for line in stream if line.strip()]


def write_rows(path, rows):
    temporary = path.with_suffix(path.suffix + '.tmp')
    with temporary.open('w') as stream:
        for row in rows:
            print(json.dumps(row, ensure_ascii=False, allow_nan=False), file=stream)
    temporary.replace(path)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_body(lines, first_line):
    body = []
    for line in lines[first_line:]:
        if line.startswith('POST:'):
            return '\n'.join(body).strip()
        assert not re.match(r'^(Conflict\{|(?:\([a-m]\) )?PRE:)', line), first_line
        if not line.startswith('--'):
            body.append(line)
    raise ValueError(first_line)


def corpus():
    old = json.loads((AUDIT / 'scope.json').read_text())
    assert old['hashes']['json'] == digest(BOOK) and old['hashes']['chains'] == digest(CHAINS)
    entries = json.loads((AUDIT / 'entries.json').read_text())
    text_lines = SOURCE.read_text().splitlines()
    translation = {}
    canonical = {row['key']: row['text'] for row in entries}
    for chain in read_rows(CHAINS):
        for record in chain['records']:
            for stage in record['stages']:
                k = stage['P']
                if stage['en'] == canonical[k] and stage['zh'] and (k not in translation or stage.get('reviewed')):
                    translation[k] = (stage['zh'], 'source_chain_reviewed' if stage.get('reviewed') else 'source_chain')
    patch = OUT / 'translation-drafts.jsonl'
    if patch.exists():
        for row in read_rows(patch):
            key = row['key']
            assert row['en'] == canonical[key], key
            translation.setdefault(key, (row['zh'], 'local_machine_draft'))
    for row in entries:
        zh, translation_status = translation.get(row['key'], (None, 'pending'))
        row.update(en_raw=source_body(text_lines, row['line']), zh=zh, translation_status=translation_status,
                   edition='mf', source='Plotto/plotto.txt')
        assert row['en_raw']
    assert len(canonical) == len(entries) == 1852
    return entries


def old_pairs():
    with (AUDIT / 'pair-review.tsv').open() as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def retrieve(entries, model_folder):
    expected = json.loads((AUDIT / 'retrieval.json').read_text())['model_hash']
    assert all(digest(model_folder / name) == value for name, value in expected.items())
    # Load only the pure numerical helpers of the legacy script. Its CLI rewrites the old audit.
    filename = AUDIT / 'retrieve.py'
    parsed = ast.parse(filename.read_text(), filename=str(filename))
    helpers = [node for node in parsed.body if isinstance(node, ast.FunctionDef)
               and node.name in {'normalize', 'lexical_similarity', 'encode'}]
    assert len(helpers) == 3
    namespace = dict(globals(), n=len(entries), model_folder=model_folder)
    exec(compile(ast.Module(body=helpers, type_ignores=[]), str(filename), 'exec'), namespace)
    texts = [row['text'] for row in entries]
    tokens = [namespace['normalize'](text) for text in texts]
    lex = namespace['lexical_similarity'](tokens)
    vectors = namespace['encode'](texts)
    emb = vectors @ vectors.T
    assert np.allclose(emb.diagonal(), 1) and np.allclose(lex.diagonal(), 1, atol=1e-5)

    labels = np.array([x['b'] for x in entries])
    cross = labels[:, None] != labels
    counts = {'cross_b': int(np.triu(cross, 1).sum()), 'same_b': int(np.triu(~cross, 1).sum())}
    assert counts == {'cross_b': 1563761, 'same_b': 150265}
    reasons = defaultdict(set)
    keys = {row['key']: i for i, row in enumerate(entries)}
    for i, j in zip(*np.nonzero(np.triu(lex >= 0.60, 1))):
        reasons[i, j].add('tfidf_threshold')
    for i, j in zip(*np.nonzero(np.triu(emb >= 0.80, 1))):
        reasons[i, j].add('embedding_threshold')
    canonical = defaultdict(list)
    for i, token in enumerate(tokens):
        for j in canonical[token]:
            reasons[j, i].add('normalized_exact')
        canonical[token].append(i)
    for name, matrix in [('tfidf', lex), ('embedding', emb)]:
        for scope, mask in [('cross_b', cross), ('same_b', ~cross)]:
            selected = np.where(mask, matrix, -2.0)
            np.fill_diagonal(selected, -2.0)
            for i, j in enumerate(selected.argmax(axis=1)):
                if selected[i, j] > -2.0:
                    pair = tuple(sorted((i, j)))
                    reasons[pair].add(f'{name}_{scope}_top1:{entries[i]["key"]}')
    for row in old_pairs():
        pair = tuple(sorted((keys[row['left']], keys[row['right']])))
        reasons[pair].add('prior_audit')

    rows = []
    for (i, j), hits in sorted(reasons.items()):
        rows.append({'left': entries[i]['key'], 'right': entries[j]['key'],
                     'scope': 'cross_b' if cross[i, j] else 'same_b',
                     'tfidf': round(float(lex[i, j]), 6), 'embedding': round(float(emb[i, j]), 6),
                     'retrieval_reasons': sorted(hits)})
    return rows, {'pairs_scored': counts, 'model_sha256': expected,
                  'thresholds': {'tfidf': 0.60, 'embedding': 0.80}}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('model_folder', type=Path)
    args = parser.parse_args()
    start = monotonic()
    entries = corpus()
    write_rows(OUT / 'conflicts.jsonl', entries)
    rows, stats = retrieve(entries, args.model_folder)
    candidate_count = Counter(row['scope'] for row in rows)
    stats.update(candidate_count=candidate_count, seconds=round(monotonic() - start, 2),
                 source_sha256=digest(SOURCE), book_sha256=digest(BOOK), chains_sha256=digest(CHAINS),
                 retrieval_helpers_sha256=digest(AUDIT / 'retrieve.py'))
    write_rows(OUT / 'candidate-index.jsonl', rows)
    (OUT / 'retrieval.json').write_text(json.dumps(stats, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(stats, ensure_ascii=False))
