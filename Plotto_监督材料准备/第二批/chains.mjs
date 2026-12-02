import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import fs from 'node:fs';
import {applyOperations, cleanText, indexBook, selectText, stageOptions} from '../../Plotto/js/engine.js';

const read = path => fs.readFileSync(new URL(path, import.meta.url), 'utf8');
const json = path => JSON.parse(read(path));
const rows = path => read(path).trim().split('\n').map(line => JSON.parse(line));
const writeRows = (path, data) => {
  const destination = new URL(path, import.meta.url);
  const temporary = new URL(path + '.tmp', import.meta.url);
  fs.writeFileSync(temporary, data.map(row => JSON.stringify(row)).join('\n') + '\n');
  fs.renameSync(temporary, destination);
};
const book = json('../../Plotto/data/plotto-mf.json');
const index = indexBook(book);
const corrections = new Map(json('../../Plotto/data/source-corrections.json').map(row => [row.id, row]));
const texts = new Map(rows('../conflicts.jsonl').map(row => [row.key, row]));
const source = read('../../Plotto/plotto.txt').split('\n');
const cat = '../../plotto-all-relations/';
const strict = rows(cat + 'Plotto_9369条原书引用情节链_中英对照.jsonl');
const prior = rows(cat + 'Plotto_9432条情节链_中英对照.jsonl');
const priorGenerator = rows(cat + 'Plotto_生成器三阶段链路.jsonl');
const archivedQA = new Map(rows(cat + 'Plotto_9432条链路_逐条核验.jsonl').flatMap(row => row.records.map(item =>
  [item.row_number, {row_number: item.row_number, continuity: item.semantic_review?.continuity ?? row.semantic_status,
    realism: item.semantic_review?.realism ?? row.realism_status, close_reading_completed: row.close_reading_completed}])));
const strictIds = new Set(strict.flatMap(row => row.records.map(r => r.row_number)));
const lookup = new Map();
const translations = new Map([...texts.values()].map(row => [row.key + '\0' + row.text, row.zh]));
const signature = (core, parts) => JSON.stringify([core, parts.map(p =>
  [p.P, p.en, p.ref ?? null, p.ref_group ?? null])]);

for (const group of prior) for (const record of group.records) {
  const key = signature(record.stages[1].P, record.stages);
  const known = lookup.get(key) ?? [];
  known.push(record);
  lookup.set(key, known);
  for (const p of record.stages) translations.set(p.P + '\0' + p.en, p.zh);
}

// Each resolution retains the actual selected source passage and role operations.
function expand(expr) {
  if (expr.type === 'choice') return expr.items.flatMap(expand);
  if (expr.type === 'sequence') return expr.items.reduce((paths, child) => {
    const tails = expand(child);
    return paths.flatMap(head => tails.map(tail => [...head, ...tail]));
  }, [[]]);
  assert.equal(expr.type, 'reference');
  if (expr.unavailable) return [];
  return (index.get(expr.id)?.variants ?? []).flatMap(target => {
    if (expr.variants.length && !expr.variants.includes(target.id)) return [];
    const excerpt = selectText(target.text, expr);
    if (excerpt === null) return [];
    const {text, notes} = applyOperations(excerpt, expr.operations);
    const P = `${expr.id}${target.id}`;
    const engineEn = cleanText(text);
    const omitParenthesis = expr.notes.includes('without the clause in parentheses');
    const en = omitParenthesis ? engineEn.replace(/\s+\(or,[^()]*\)$/, '') : engineEn;
    assert.ok(!omitParenthesis || en !== engineEn, expr.label);
    const correction = expr.correctionId ? corrections.get(expr.correctionId) : null;
    assert.ok(!expr.correctionId || correction, expr.correctionId);
    return [[{P, id: expr.id, source: texts.get(P).line, source_B: texts.get(P).b, ref: expr.label,
      section: expr.section, option_numbers: expr.numbers, operations: expr.operations,
      notes: [...notes, ...expr.notes], correction: correction?.id ?? null,
      editorial: Boolean(correction && correction.kind !== 'transcription'),
      complete: !expr.section && !expr.numbers.length, en,
      ...(en !== engineEn ? {engine_en: engineEn, source_text_instruction: 'omit_final_parenthetical_alternative'} : {})}]];
  });
}

function enumerateStage(variant, direction, line) {
  return variant[direction].flatMap((group, groupIndex) => expand(group.expression).map(parts => ({
    group_index: groupIndex, group: group.label,
    parts: parts.map(p => ({...p, ref_group: group.label, ref_line: line})),
  })));
}

const catalog = [];
const byP = new Map([...texts.keys()].map(key => [key, []]));
const unique = new Map();
const published = new Map();
for (const [key, row] of texts) {
  const variant = index.get(row.id).variants.find(v => `${row.id}${v.id}` === key);
  const preLine = row.line;
  const postLine = source.findIndex((line, i) => i >= preLine && line.startsWith('POST:')) + 1;
  assert.ok(postLine > preLine);
  const before = enumerateStage(variant, 'before', preLine);
  const after = enumerateStage(variant, 'after', postLine);
  // One-sided references are retained separately, including when the engine would auto-fill the other side.
  const engineBefore = new Set(stageOptions(book, key, 'before').map(g => g.groupIndex));
  const leadStates = new Map();
  for (const pre of [null, ...before]) {
    const initial = [row.id, ...(pre?.parts.map(p => p.id) ?? [])];
    const excluded = new Set(initial);
    const leadKey = initial.join(',');
    if (!leadStates.has(leadKey)) leadStates.set(leadKey,
      new Set(stageOptions(book, key, 'after', initial.slice(1)).map(g => g.groupIndex)));
    const engineAfter = leadStates.get(leadKey);
    const preAllowed = pre ? engineBefore.has(pre.group_index) && pre.parts.every(p => p.id !== row.id) : engineBefore.size === 0;
    for (const post of [null, ...after]) {
      if (!pre && !post) continue;
      const postAllowed = post ? engineAfter.has(post.group_index) && post.parts.every(p => !excluded.has(p.id)) : engineAfter.size === 0;
      const core = {P: key, id: row.id, source: row.line, source_B: row.b, en: row.text, complete: true};
      const parts = [...(pre?.parts ?? []), core, ...(post?.parts ?? [])];
      const stages = parts.map((p, i) => ({...p, position: i < (pre?.parts.length ?? 0) ? 'lead_up' :
        i === (pre?.parts.length ?? 0) ? 'main_conflict' : 'carry_on',
        zh: translations.get(p.P + '\0' + p.en) ?? null}));
      const terminal = stages.at(-1);
      const C = terminal.complete ? book.terminalClauses[terminal.P] ?? [] : [];
      const supplemental = stages.some(p => p.editorial);
      const preCore = pre?.parts.some(p => p.id === row.id) ?? false;
      const postCore = post?.parts.some(p => p.id === row.id) ?? false;
      const reusedPreNumber = post?.parts.some(p => pre?.parts.some(t => t.id === p.id)) ?? false;
      const exclusions = [...(preCore || postCore ? ['shares_core_number'] : []),
        ...(reusedPreNumber ? ['after_shares_leadup_number'] : []),
        ...(!pre && engineBefore.size ? ['lead_up_omitted'] : []),
        ...(!post && engineAfter.size ? ['carry_on_omitted'] : [])];
      const strictKey = signature(key, stages);
      const refs = (lookup.get(strictKey) ?? []).filter(r => JSON.stringify(r.C) === JSON.stringify(C));
      const identity = JSON.stringify([strictKey, pre?.group_index ?? null, post?.group_index ?? null]);
      if (unique.has(identity)) continue;
      const id = 'r_' + createHash('sha256').update(identity).digest('hex').slice(0, 20);
      unique.set(identity, id);
      for (const ref of refs) {
        const list = published.get(ref.row_number) ?? [];
        list.push(id);
        published.set(ref.row_number, list);
      }
      const route = {id, P: stages.map(p => p.P), core: key, B: row.b, C, stages, terminal: terminal.P,
        shape: !pre ? 'core_after' : !post ? 'before_core' : stages.length > 3 ? 'compound' : 'three_stage',
        original_reference: !supplemental, engine_selectable: preAllowed && postAllowed,
        engine_exact_text: preAllowed && postAllowed && !stages.some(p => p.engine_en),
        exclusions, before_group_index: pre?.group_index ?? null, after_group_index: post?.group_index ?? null,
        prior_row_numbers: refs.map(r => r.row_number), strict_row_numbers: refs.map(r => r.row_number).filter(r => strictIds.has(r)),
        existing_continuity_checks: refs.map(r => archivedQA.get(r.row_number)).filter(Boolean)};
      catalog.push(route);
      stages.forEach((part, position) => byP.get(part.P).push([id, position, part.position]));
    }
  }
}

const report = {strict_source_sequences: strict.length, strict_source_records: strictIds.size,
  matched_strict_records: [...strictIds].filter(id => published.has(id)).length,
  unmatched_strict_rows: [...strictIds].filter(id => !published.has(id)),
  strict_records_with_multiple_source_resolutions: [...strictIds].filter(id => (published.get(id)?.length ?? 0) > 1).length,
  prior_generator_rows: priorGenerator.length,
  catalog_routes: catalog.length, original_routes: catalog.filter(x => x.original_reference).length,
  engine_routes: catalog.filter(x => x.engine_selectable).length,
  engine_exact_text_routes: catalog.filter(x => x.engine_exact_text).length,
  original_blocked_number_routes: catalog.filter(x => x.original_reference && x.exclusions.some(e => e.endsWith('number'))).length,
  unique_by_P: byP.size, zero_route_P: [...byP].filter(([, positions]) => !positions.length).length};
const generatorKey = (core, P, B, C, pre, post) => JSON.stringify([core, P, B, C, pre, post]);
const byGeneratorKey = new Set(catalog.filter(row => row.engine_selectable).map(row => generatorKey(
  row.core, row.P, row.B, row.C,
  row.before_group_index === null ? null : row.before_group_index + 1,
  row.after_group_index === null ? null : row.after_group_index + 1)));
report.prior_generator_rows_matched_by_p_order_groups_and_C = priorGenerator.filter(row => byGeneratorKey.has(
  generatorKey(row.main, row.chain, row.B, row.ending_C, row.pre?.group ?? null, row.post?.group ?? null))).length;
assert.ok(catalog.some(x => x.core === '519b' && x.P.join(' ') === '519a 519b' && !x.engine_selectable));
assert.ok(catalog.some(x => x.core === '984' && x.P.join(' ') === '1001b 984 1001b' &&
  x.stages[0].en !== x.stages[2].en && !x.engine_selectable));
assert.equal(report.unique_by_P, 1852);
assert.equal(report.matched_strict_records, 9385);
assert.equal(report.prior_generator_rows_matched_by_p_order_groups_and_C, priorGenerator.length);
writeRows('./routes.jsonl', catalog);
writeRows('./routes_by_P.jsonl', [...byP].map(([P, appearances]) => ({P, appearances})));
writeRows('./published_route_map.jsonl', [...published].map(([row_number, route_ids]) => ({row_number, route_ids})));
writeRows('./unresolved_or_filtered_references.jsonl', rows('../../Plotto_B系统审计/reference-differences.jsonl'));
fs.writeFileSync(new URL('./route-summary.json', import.meta.url), JSON.stringify(report, null, 2) + '\n');
console.log(report);
