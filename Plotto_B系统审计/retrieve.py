"""Run local TF-IDF and MiniLM retrieval. See the report for the model revision."""
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path
import json
import re
import sys
import unicodedata

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

folder = Path(__file__).resolve().parent
model_folder = Path(sys.argv[1])
entries = json.loads((folder / 'entries.json').read_text())
sample = json.loads((folder / 'sample.json').read_text())
sample_ids = {entry['key'] for entry in sample}
labels = np.array([e['b'] for e in entries])
numbers = np.array([e['id'] for e in entries])
texts = [e['text'] for e in entries]
n = len(texts)

def normalize(text):
    text = unicodedata.normalize('NFKC', text).replace('’', "'").lower()
    return tuple(re.findall(r"[a-z0-9]+(?:[-'][a-z0-9]+)*", text))

def lexical_similarity(tokens):
    postings = defaultdict(list)
    for i, doc in enumerate(tokens):
        counts = Counter(doc) + Counter(zip(doc, doc[1:]))
        for term, count in counts.items():
            postings[term].append((i, 1 + np.log(count)))
    dot = np.zeros((n, n), np.float32)
    for post in postings.values():
        idx, weights = map(np.array, zip(*post))
        weights *= 1 + np.log((n + 1) / (len(post) + 1))
        dot[np.ix_(idx, idx)] += weights[:, None] * weights[None, :]
    norms = np.sqrt(dot.diagonal())
    return dot / np.outer(norms, norms)

def encode(sentences):
    tokenizer = Tokenizer.from_file(str(model_folder / 'tokenizer.json'))
    tokenizer.enable_padding()
    tokenizer.enable_truncation(max_length=256)
    options = ort.SessionOptions()
    options.intra_op_num_threads = 4
    session = ort.InferenceSession(str(model_folder / 'model.onnx'), options, providers=['CPUExecutionProvider'])
    rows = []
    for start in range(0, len(sentences), 32):
        encoded = tokenizer.encode_batch(sentences[start:start+32])
        inputs = {
            'input_ids': np.array([row.ids for row in encoded], dtype=np.int64),
            'attention_mask': np.array([row.attention_mask for row in encoded], dtype=np.int64),
            'token_type_ids': np.array([row.type_ids for row in encoded], dtype=np.int64),
        }
        hidden = session.run(['last_hidden_state'], inputs)[0]
        mask = inputs['attention_mask'][..., None]
        pooled = (hidden * mask).sum(axis=1) / mask.sum(axis=1)
        rows.append(pooled / np.linalg.norm(pooled, axis=1, keepdims=True))
    return np.vstack(rows)

tokens = [normalize(t) for t in texts]
lex = lexical_similarity(tokens)
lookup = {e['key']: i for i, e in enumerate(entries)}
book = json.loads((folder.parent / 'Plotto/data/plotto-mf.json').read_text())
clauses = [c['text'] for c in book['clauses']['b'] if c['id'] != 62]
contexts = [e for e in sample if e['context']]
vectors = encode(texts + clauses + [' '.join(x['text'] for x in e['context']['stages']) for e in contexts])
num_clauses = len(clauses)
emb = vectors[:n] @ vectors[:n].T
assert np.allclose(emb.diagonal(), 1)
assert np.allclose(lex.diagonal(), 1, atol=1e-5)
cross = labels[:, None] != labels
same = (labels[:, None] == labels) & (numbers[:, None] != numbers)

def ranking(scores, mask, k):
    i, j = np.nonzero(np.triu(mask, 1))
    order = np.argsort(-scores[i, j], kind='stable')[:k]
    return [(int(i[ix]), int(j[ix])) for ix in order]

def report_pair(i, j):
    return {'left': entries[i]['key'], 'right': entries[j]['key'], 'leftB': int(labels[i]),
            'rightB': int(labels[j]), 'tfidf': round(float(lex[i, j]), 4),
            'embedding': round(float(emb[i, j]), 4)}

top_lex = ranking(lex, cross, 20)
top_emb = ranking(emb, cross, 20)
top = [(tuple(pair), report_pair(*pair)) for pair in dict.fromkeys(top_lex + top_emb)]
top = [{**record, 'tfidf_rank': top_lex.index(pair)+1 if pair in top_lex else None,
        'embedding_rank': top_emb.index(pair)+1 if pair in top_emb else None} for pair, record in top]

out_max = np.where(cross, emb, -1).max(axis=1)
in_max = np.where(same, emb, -1).max(axis=1)
profiles = []
auc = {}
for i in np.flatnonzero(in_max >= 0):
    negatives = np.sort(emb[i, cross[i]])
    positives = emb[i, same[i]]
    lower = np.searchsorted(negatives, positives, side='left')
    upper = np.searchsorted(negatives, positives, side='right')
    auc[i] = ((lower + upper) / (2 * len(negatives))).mean()
for b in sorted(set(labels)):
    ix = np.where(labels == b)[0]
    qualified = [i for i in ix if in_max[i] >= 0]
    low = sorted(qualified, key=lambda i: in_max[i] - out_max[i])[:3]
    profiles.append({'b': int(b), 'n': len(ix), 'same_label_comparison_n': len(qualified),
                     'cross_closer': sum(bool(out_max[i] > in_max[i]) for i in qualified),
                     'mean_pair_auc': round(float(np.mean([auc[i] for i in qualified])), 4) if qualified else None,
                     'median_nearest_same': round(float(np.median(in_max[qualified])),4) if qualified else None,
                     'median_nearest_cross': round(float(np.median(out_max[ix])),4),
                     'review': [{'key': entries[i]['key'],
                                 'nearest_in': entries[np.where(same[i], emb[i], -1).argmax()]['key'],
                                 'nearest_out': entries[np.where(cross[i], emb[i], -1).argmax()]['key']} for i in low]})

anchors = []
for index, entry in enumerate(entries):
    if entry['key'] not in sample_ids:
        continue
    scores = {'tfidf': (lex, .60), 'embedding': (emb, .80)}
    hit = []
    for method, (matrix, cutoff) in scores.items():
        j = np.where(cross[index], matrix[index], -1).argmax()
        if matrix[index, j] >= cutoff:
            hit.append({'method': method, **report_pair(index, j)})
    anchors.append({'key': entry['key'], 'candidates': hit})

clause_vecs = vectors[n:n+num_clauses]
clause_top = []
for j, entry in enumerate(contexts):
    i = lookup[entry['key']]
    single, chain = (vectors[[i, n+num_clauses+j]] @ clause_vecs.T).argmax(axis=1)+1
    clause_top.append({'key': entry['key'], 'b': entry['b'], 'single_top1': int(single), 'chain_top1': int(chain)})

canonical = defaultdict(set)
for item, b in zip(tokens, labels):
    canonical[item].add(int(b))

out = {'model_hash': {name: sha256((model_folder / name).read_bytes()).hexdigest()
                      for name in ('model.onnx', 'tokenizer.json')},
       'cross_pairs': int(np.triu(cross, 1).sum()),
       'exact_normalized_cross_texts': sum(len(bs)>1 for bs in canonical.values()),
       'mean_pair_auc': round(float(np.mean(list(auc.values()))), 4),
       'candidates': top, 'random_anchors': anchors, 'same_b': profiles, 'clause_top1_probe': clause_top}
(folder / 'retrieval.json').write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n')
print('Distinct cross-B candidate pairs:', len(top))
print('Random anchors with >=1 candidate:', sum(bool(r['candidates']) for r in anchors))
print('Local files SHA-256:', out['model_hash'])
