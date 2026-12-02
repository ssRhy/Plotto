import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import fs from 'node:fs';
import {cleanText, indexBook, renderOutline, selectText, stageOptions} from '../Plotto/js/engine.js';

const read = (path) => fs.readFileSync(new URL(path, import.meta.url), 'utf8');
const json = (path) => JSON.parse(read(path));
const write = (path, data) => fs.writeFileSync(new URL(path, import.meta.url), JSON.stringify(data, null, 2) + '\n');
const writeRows = (path, rows) => fs.writeFileSync(new URL(path, import.meta.url), rows.map(row => JSON.stringify(row)).join('\n') + '\n');
const bookFile = '../Plotto/data/plotto-mf.json';
const book = json(bookFile);
const index = indexBook(book);
const hash = (data) => createHash('sha256').update(data).digest('hex');
const seed = 'plotto-b-audit-v1';
const randomOrder = (scope, key) => hash(`${seed}/${scope}/${key}`);
const directions = ['before', 'after'];
const entries = [];

let number;
const lines = new Map();
read('../Plotto/plotto.txt').split('\n').forEach((line, i) => {
  const newNumber = /^Conflict\{(\d+)\}$/.exec(line);
  if (newNumber) number = newNumber[1];
  const pre = /^(?:\(([a-m])\) )?PRE: /.exec(line);
  if (pre) lines.set(number + (pre[1] ?? ''), i + 1);
});

function targets(ref) {
  return (index.get(ref.id)?.variants ?? []).filter((target) => !ref.unavailable &&
    (!ref.variants.length || ref.variants.includes(target.id)) && selectText(target.text, ref) !== null);
}

// Enumerate complete, usable branches. A blocked leaf cannot survive as part of a sequence.
function solutions(expr, excluded) {
  if (expr.type === 'reference') {
    return excluded.has(expr.id) || !targets(expr).length ? [] : [[expr.id]];
  }
  if (expr.type === 'choice') return expr.items.flatMap(child => solutions(child, excluded));
  return expr.items.reduce((paths, child) =>
    paths.flatMap(path => solutions(child, excluded).map(tail => [...path, ...tail])), [[]]);
}

const leaves = (expr) => expr.type === 'reference' ? [expr] : expr.items.flatMap(leaves);
const groups = [];
for (const conflict of book.conflicts) {
  for (const variant of conflict.variants) {
    const key = `${conflict.id}${variant.id}`;
    const coreExcluded = new Set([conflict.id]);
    entries.push({key, id: conflict.id, b: conflict.bClause, line: lines.get(key), text: cleanText(variant.text)});
    const prePaths = variant.before.flatMap(g => solutions(g.expression, coreExcluded));
    const preSets = new Map((prePaths.length ? prePaths : [[]]).map(path => {
      const ids = [...new Set(path)].sort((a, b) => a - b);
      return [ids.join(','), ids];
    }));
    for (const direction of directions) {
      const scenarios = direction === 'before' ? [[]] : [...preSets.values()];
      const available = scenarios.map(ids => new Set(stageOptions(book, key, direction, ids).map(g => g.groupIndex)));
      variant[direction].forEach((group, groupIndex) => {
        const rawBranchCount = solutions(group.expression, new Set()).length;
        const baseBranchCount = solutions(group.expression, coreExcluded).length;
        const onStage = scenarios.map((path, i) => {
          const paths = solutions(group.expression, new Set([conflict.id, ...path]));
          assert.equal(paths.length > 0, available[i].has(groupIndex), `${key}/${direction}/${groupIndex}`);
          return paths.length;
        });
        groups.push({
          key, direction, groupIndex, label: group.label,
          leaves: leaves(group.expression).map(ref => ({
            label: ref.label, key: ref.id, targets: targets(ref).map(t => `${ref.id}${t.id}`), repair: ref.correctionId ?? null,
          })),
          rawBranchCount, baseBranchCount, stageMin: Math.min(...onStage), stageMax: Math.max(...onStage),
        });
      });
    }
  }
}

assert.equal(entries.length, 1852);
assert.ok(entries.every(entry => entry.line));
assert.ok(groups.some(g => g.key === '519b' && g.label === '519a' && g.rawBranchCount === 1 && g.baseBranchCount === 0));

const bookChainsFile = '../plotto-all-relations/Plotto_9369条原书引用情节链_中英对照.jsonl';
const chainsByMain = new Map();
for (const line of read(bookChainsFile).trim().split('\n')) {
  const chain = JSON.parse(line);
  for (const record of chain.records) {
    // The matched comparison uses one passage per stage and no editorial repair.
    if (record.stages.length !== 3 || chain.chain.length !== 3) continue;
    const main = chain.chain[1];
    assert.equal(record.stages[1].P, main);
    const rank = randomOrder('chain', `${main}/${chain.chain.join('/')}/${record.row_number}`);
    if (!chainsByMain.has(main) || rank < chainsByMain.get(main).rank) {
      chainsByMain.set(main, {rank, chain: chain.chain, record: record.row_number, b: record.B,
        stages: record.stages.map(stage => ({key: stage.P, line: stage.source,
          reference: stage.ref ?? null, group: stage.ref_group ?? null, text: stage.en}))});
    }
  }
}
const selected = [...entries].sort((a, b) => randomOrder('entry', a.key).localeCompare(randomOrder('entry', b.key))).slice(0, 96);
const selectedEntries = new Set(selected.map(entry => entry.key));
const sample = entries.filter(entry => selectedEntries.has(entry.key)).map((entry) => {
  const context = chainsByMain.get(entry.key) ?? null;
  assert.ok(!context || context.b === entry.b);
  assert.ok(!context || context.stages[1].text === entry.text,
    `${entry.key}: published core differs from generator, inspect before grading`);
  return {...entry, context};
});

function replayStage(state, direction, target) {
  const options = renderOutline(book, state)[direction].options;
  for (const option of options.filter(option => option.label === target.group)) {
    for (let seed = 0; seed < 512; seed++) {
      const request = {seed, group: option.groupIndex};
      const stage = renderOutline(book, {...state, [direction]: request})[direction];
      const [entry] = stage.entries;
      if (stage.entries.length === 1 && `${entry.id}${entry.variant}` === target.key &&
          entry.reference === target.reference && entry.text === target.text) return request;
    }
  }
  assert.fail(`No generator replay for ${state.main}/${direction}/${target.key}/${target.group}`);
}

for (const {key, context} of sample.filter(entry => entry.context)) {
  const state = {v: 1, edition: book.edition, hash: book.sourceHash, main: key,
    a: 15, c: 15, before: {seed: 0}, after: {seed: 0}, names: {a: '', b: ''}};
  state.before = replayStage(state, 'before', context.stages[0]);
  state.after = replayStage(state, 'after', context.stages[2]);
  context.replay = {before: state.before, after: state.after};
}
const variantGroups = book.conflicts.filter(conflict => conflict.variants.length > 1);
const selectedGroups = new Set([...variantGroups]
  .sort((a, b) => randomOrder('variant-group', a.id).localeCompare(randomOrder('variant-group', b.id)))
  .slice(0, 28).map(conflict => conflict.id));
const variantSample = variantGroups.filter(conflict => selectedGroups.has(conflict.id))
  .map(conflict => ({id: conflict.id, b: conflict.bClause, entries: entries.filter(entry => entry.id === conflict.id)}));

const counts = (rows) => ({groups: rows.length, variants: new Set(rows.map(row => row.key)).size});
const blocked = groups.filter(g => g.rawBranchCount > g.baseBranchCount);
const dynamic = groups.filter(g => g.stageMin < g.baseBranchCount);
const summaries = {
  seed, hashes: {bookSource: book.sourceHash, json: hash(read(bookFile)), chains: hash(read(bookChainsFile))},
  counts: {numbers: book.conflicts.length, variants: entries.length, labels: new Set(entries.map(e=>e.b)).size,
    multiVariantGroups: variantGroups.length, variantsOfMultiVariantGroups: variantGroups.reduce((n,c)=>n+c.variants.length,0),
    chainEligible: chainsByMain.size, randomN: sample.length, matchedN: sample.filter(e=>e.context).length},
  references: {
    total: counts(groups), rawUnresolvable: counts(groups.filter(g => !g.rawBranchCount)),
    coreFilterLost: counts(blocked.filter(g => !g.baseBranchCount)), coreFilterNarrowed: counts(blocked.filter(g => g.baseBranchCount)),
    affectedByCoreFilter: counts(blocked),
    coreNumberLeafOccurrences: groups.flatMap(g=>g.leaves.filter(l=>l.key===Number.parseInt(g.key,10)&&l.targets.length)).length,
    after: counts(groups.filter(g => g.direction === 'after')),
    afterInitiallyEligible: counts(groups.filter(g => g.direction === 'after' && g.baseBranchCount)),
    afterLostForSomeBefore: counts(dynamic.filter(g => g.stageMin === 0 && g.stageMax > 0)),
    afterLostForEveryBefore: counts(dynamic.filter(g => g.stageMax === 0)),
    afterNarrowedNeverLost: counts(dynamic.filter(g => g.stageMin > 0)),
    afterAffected: counts(dynamic),
    affectedByEitherFilter: counts([...blocked, ...dynamic]),
    withExactCoreVariant: counts(blocked.filter(g => g.leaves.some(l => l.targets.includes(g.key)))),
    withDifferentVariantOfCore: counts(blocked.filter(g => g.leaves.some(l => l.key === Number.parseInt(g.key, 10) &&
      l.targets.some(target => target !== g.key)))),
    repairedLeaves: groups.flatMap(g=>g.leaves.filter(l=>l.repair)).length,
    projectCorrectionLedger: Object.groupBy(json('../Plotto/data/source-corrections.json'), row => row.kind),
  },
};
for (const [kind, ledger] of Object.entries(summaries.references.projectCorrectionLedger)) {
  summaries.references.projectCorrectionLedger[kind] = ledger.length;
}

write('./scope.json', summaries);
write('./entries.json', entries);
write('./sample.json', sample);
write('./variant-sample.json', variantSample);
writeRows('./reference-differences.jsonl', groups.filter(g => blocked.includes(g) || dynamic.includes(g) ||
  !g.rawBranchCount || g.leaves.some(l=>l.repair || !l.targets.length)));
console.log(JSON.stringify(summaries, null, 2));
