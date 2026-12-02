"""Fill previously untranslated complete passages with drafts from local Argos weights."""
import argparse
import json
from pathlib import Path
import re

import ctranslate2
import sentencepiece


folder = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('model', type=Path)
args = parser.parse_args()
tokenizer = sentencepiece.SentencePieceProcessor(model_file=str(args.model / 'sentencepiece.model'))
translator = ctranslate2.Translator(str(args.model / 'model'), device='cpu', compute_type='int8',
                                    inter_threads=2, intra_threads=2)
entries = [json.loads(line) for line in (folder / 'conflicts.jsonl').open()]
drafts = [entry for entry in entries if not entry['zh']]
parts = [(entry['key'], segment.strip()) for entry in drafts
         for segment in re.split(r'\s*·\s*', entry['text']) if segment.strip()]
translations = {e['key']: [] for e in drafts}
for start in range(0, len(parts), 96):
    batch = parts[start:start + 96]
    tokens = tokenizer.encode([segment for _, segment in batch], out_type=str)
    results = translator.translate_batch(tokens, batch_type='tokens', max_batch_size=720, beam_size=1,
                                         max_input_length=512, max_decoding_length=300)
    for (key, _), result in zip(batch, results, strict=True):
        translations[key].append(tokenizer.decode(result.hypotheses[0]))

temp = folder / 'translation-drafts.jsonl.tmp'
with temp.open('w') as stream:
    for entry in drafts:
        key = entry['key']
        zh = '｜'.join(translations[key])
        assert zh, key
        print(json.dumps({'key': key, 'en': entry['text'], 'zh': zh}, ensure_ascii=False), file=stream)
temp.replace(folder / 'translation-drafts.jsonl')
print(f'Local translation drafts: {len(drafts)}')
