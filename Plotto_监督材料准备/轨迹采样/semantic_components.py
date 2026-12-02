"""Evidence extraction for Plotto's existing labels and effective Conflict texts."""

import ast
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

from sample_routes import PREP, rows
from enumerate_pairs import stage_key, marriage_evidence


ROOT = PREP.parent
BATCH2 = PREP / '第二批'
BATCH3 = PREP / '第三批'

# These are evidence cues. They leave the original A, B, C and P labels intact.
SIGNALS = {
    'love': r'falls? in love|in love with|loves? (?:his|her|A\b|B\b)|love affair',
    'marriage': r'\bmarried\b|wife|husband|vows? that forbid',
    'obligation': r'\bduty\b|obligation|pledge|vow|sacred honor',
    'help': r'\bhelp\w*|altruism|renders? .{0,20}service|rescu\w*|sav(?:es?|ed|ing)|assistance',
    'coercion': r'threaten\w*|compel\w*|blackmail\w*|forbid\w*|persecut\w*',
    'constraint': r'imprison\w*|prisoner|trapp?\w*|held captive|bound to|arrest\w*',
    'disguise': r'pretend\w*|impersonat\w*|disguis\w*|as an unknown|assum\w* .{0,25}(?:name|identity|character)|\balias\b|incognito',
    'fraud': r'defraud\w*|swindl\w*|forg(?:e|es|ed|ery|ing)|steal\w*|stolen|trick\w*|fraud\w*|deceiv\w*',
    'misjudgment': r'mistak\w*|misjudg\w*|wrongly|falsely|false suspic\w*|self-deception|under the impression',
    'belief': r'thinks?\b|suppos\w*|believ\w*|suspic\w*|fanci\w*',
    'secrecy': r'secret\w*|unknown to|conceal\w*|hid(?:e|es|ing|den)|clandestin\w*',
    'investigation': r'investigat\w*|search\w*|detectiv\w*|\bclues?\b|finds? evidence|seeks? to discover|unravel\w*',
    'confession': r'confess\w*|makes? an important revelation|tells? the truth|confides? in',
    'flight': r'\bescap(?:e|es|ed|ing)\b|flees?\b|fugitive|elop\w*|runs? away',
    'release': r'\brescu(?:es?|ed)\b|escap(?:es?|ed) from (?:prison|danger|captivity)|sets? .{0,35}free|released from',
    'failure': r'fails?\b|failures?\b|loses?\b|loss of|ruin\w*|bankrupt\w*|defeat\w*',
    'death': r'\bdies\b|death|kill\w*|died|deceased|murder\w*|fatal\w*|perish\w*',
    'sacrifice': r'sacrific\w*|surrenders?|renounc\w*|gives? (?:up|his life|her life)|forego\w*',
    'reconcile': r'reconcil\w*|returns? (?:humbly )?to (?:his wife|her husband)|forgiv\w*|comes? to an agreement',
    'resolve': r'succeeds?\b|foils?\b|outwits?\b|triumph\w*|victor\w*|cleared of|correction|restores?\b',
    'recognition': r'realiz\w*|recogni[sz]\w*|regret\w*|learns?\b|discovers? (?:the )?(?:truth|folly)|error\w*|eyes are opened',
    'enduring_change': r'permanent\w*|complete\w* character|for the rest of|throughout .{0,18}life|never again|changes? .{0,20}for good',
    'conscience': r'conscience|peace of mind|repent\w*|remorse|spiritual\w*|\bpenance\b',
    'unresolved': r'no one knows|unable to (?:give|explain)|still (?:unknown|unsolved)|baffles?|baffling|never finds?',
    'supernatural': r'superstiti\w*|witch\w*|clairvoy\w*|psychic|telepath\w*|hallucina\w*|\bghost\w*|\bspirits?\b(?! of )',
    'danger': r'danger\w*|peril\w*|misfortune|ordeal|disaster|catastroph\w*|\bcrisis\b',
}
PATTERNS = {key: re.compile(pattern, re.I) for key, pattern in SIGNALS.items()}
ROLE = re.compile(r'(?<![\w-])(?:A|B)(?:X|-\d+)?(?![\w-])|(?<![\w-])(?:F|M|CH)(?:-[AB](?:-\d+)?|\b)')
C_EVIDENCE = {
    1: [('代价或损失', {'failure','death','danger'})],
    2: [('困局解除或关系修复', {'resolve','reconcile','release'})],
    3: [('阴谋或威胁', {'fraud','coercion','secrecy'}), ('击破或阻止', {'resolve'})],
    4: [('灾祸或严重代价', {'death','danger','failure'})],
    5: [('磨难', {'danger','constraint','death'}), ('认知所得', {'recognition','resolve'})],
    6: [('为他人或事务付出代价', {'sacrifice','death'})],
    7: [('原有看法或误判', {'belief','misjudgment'}), ('认识改变', {'recognition','resolve'})],
    8: [('良心、悔悟或精神所得', {'conscience','recognition','resolve'})],
    9: [('实际成功或脱困', {'resolve','reconcile'})],
    10: [('清楚的错误或过失', {'misjudgment','belief','recognition'}), ('纠正或化解', {'resolve','recognition','reconcile'})],
    11: [('伪装或假身份', {'disguise','fraud'}), ('看出伪装的后果', {'recognition','failure'})],
    12: [('处境复杂或受到威胁', {'coercion','constraint','danger','fraud'}), ('保全清白或恢复诚信', {'resolve','confession'})],
    13: [('谜团仍然未解', {'unresolved'})],
    14: [('持久完整的转变', {'enduring_change'})],
}

# Explicit end readings from this session and the project outline audit.
HUMAN_ENDS = {
    ('391', 2): ('supported', '认清误判后谦逊回到妻子身边，复合是结尾实际结果。'),
    ('391', 1): ('possible', '解开纠葛前有代价，末段的落点仍是回到妻子身边。'),
    ('386', 1): ('supported', '听信奉承离开妻子后事业全部失败。'),
    ('571', 13): ('supported', '回家时神志不清且无法解释失踪。'),
    ('918b', 14): ('needs_detail', '写明品格变好，尚需补出彻底且持久。'),
    ('58b', 4): ('needs_detail', '买戒指和登报完成了欺骗，末段尚无灾难。'),
    ('53', 4): ('supported', '爱人死亡，主人公长期丧失对现实的正确认识。'),
    ('557a', 4): ('supported', '主人公因共谋丧生。'),
    ('557b', 4): ('supported', '原配和私奔对象在事故中死亡。'),
    ('438', 4): ('needs_detail', '原文只写丈夫藏匿并假装死亡，尚需交代给恋情造成的灾难。'),
    ('400', 4): ('needs_detail', '发现情人另爱他人，灾难效果取决于成文。'),
    ('418', 10): ('supported', '女方从经历中看出自己出走是错误。'),
    ('321b', 10): ('needs_detail', '父母拆散恋人，让主人公反思，尚未发生实际纠错。'),
}


def encode_texts(texts, model_folder):
    model_folder = Path(model_folder)
    old = ROOT / 'Plotto_B系统审计'
    expected = json.loads((old/'retrieval.json').read_text())['model_hash']
    for name in ('model.onnx','tokenizer.json'):
        assert sha256((model_folder/name).read_bytes()).hexdigest() == expected[name], name
    # Reuse the original project's inference helper without running its export.
    definition = next(node for node in ast.parse((old/'retrieve.py').read_text()).body
                      if isinstance(node, ast.FunctionDef) and node.name == 'encode')
    scope = {'model_folder':model_folder,'Tokenizer':Tokenizer,'ort':ort,'np':np}
    exec(compile(ast.Module(body=[definition], type_ignores=[]), str(old/'retrieve.py'), 'exec'), scope)
    return scope['encode'](texts)


def source_evidence():
    cores = {r['P']:r for r in rows(BATCH2/'core_B_evidence.jsonl')}
    for item in rows(BATCH3/'pilot_core_B_reviews.jsonl'):
        rec = cores[item['P']]
        if item.get('core_grade') is not None:
            rec.update(grade=item['core_grade'], reason_zh=item.get('reason_zh'), review_state='phase3_close_reading')
    paths = {r['route_id']:r for r in rows(BATCH2/'route_B_evidence.jsonl')}
    for item in rows(BATCH3/'pilot_route_B_reviews.jsonl'):
        paths[item['route_id']].update(grade=item['grade'],reason_zh=item['reason_zh'],review_state='phase3_close_reading')
    comparisons = {}
    short_mechanism = {}
    for group in rows(PREP/'variant_groups.jsonl'):
        for v in group['variants']:
            if v.get('mechanism_zh'):
                short_mechanism[v['key']]=v['mechanism_zh']
        for review in group['pairs']:
            comparisons[frozenset((review['left'],review['right']))]=review
    for filename in ('same_b_candidates.jsonl','cross_b_candidates.jsonl'):
        for item in rows(PREP/filename):
            if item['review_state']=='ai_reviewed':
                comparisons[frozenset((item['left_key'],item['right_key']))]=item
    return cores, paths, comparisons, short_mechanism


def make_stage(index, stage, cores, short_mechanism):
    en=stage['en']
    notes = {}
    for signal, pattern in PATTERNS.items():
        matches = list(pattern.finditer(en))
        if matches:
            # Store literal spans around the first two hits to keep the actor and object inspectable.
            notes[signal]=[en[max(m.start()-35,0):min(m.end()+45,len(en))].strip() for m in matches[:2]]
    original=cores[stage['P']]
    return {'id':index,'P':stage['P'],'en':en,'zh':stage.get('zh'),'source_line':stage['source'],
            'role_operations':stage.get('operations',[]),'section':stage.get('section'),
            'options':stage.get('option_numbers',[]),'roles':sorted(set(ROLE.findall(en))),
            'automated_semantic_quotes':notes,'exact_full_source':en==original['en'],
            'reviewed_mechanism_zh':short_mechanism.get(stage['P']) if en==original['en'] else None}


def ending_evidence(stage, indices):
    results={}
    terms=set(stage['automated_semantic_quotes'])
    for c in indices:
        if c not in C_EVIDENCE:
            continue
        proof=HUMAN_ENDS.get((stage['P'],c)) if stage['exact_full_source'] else None
        matches={}
        missing=[]
        for condition, cues in C_EVIDENCE[c]:
            found=terms&cues
            if found:
                matches[condition]=sorted(found)
            else:
                missing.append(condition)
        results[c]={'state':proof[0] if proof else 'cues' if not missing else 'needs_detail',
                    'method':'close_reading' if proof else 'semantic_cues',
                    'reason_zh':proof[1] if proof else None,'signal_groups':matches,
                    'missing_cue_groups':missing}
    return results


def a_evidence(stages):
    result=defaultdict(list)
    for stage in stages[:2]:
        en=stage['en']
        if proof:=marriage_evidence({**stage,'source':stage['source_line']}):
            result[2].append(proof)
        else:
            for pattern in (r'\bA and B, man and wife\b', r'(?<![\w-])A, (?:the )?husband of\b',
                            r"\bA[’']s (?:wife|marital discontent)\b",
                            r'(?<![\w-])A[^·.!?]{0,48}\bhis wife\b'):
                if match:=re.search(pattern,en):
                    result[2].append({'value':True,'quote_en':match[0],'P':stage['P']})
                    break
        if match:=re.search(r'(?<![\w-])A(?: loves (?:B|his sweetheart)|(?:, | is | falls? )in love)',en):
            result[1].append({'value':True,'quote_en':match[0],'P':stage['P']})
    return dict(result)


def make_route(route, stages, core_record, route_record):
    scope='route' if route_record.get('grade') else 'core' if core_record.get('grade') else 'semantic_cues'
    core_hits=defaultdict(list)
    for e in core_record.get('automated_cues',[]):
        quote=e['quote_en']
        if quote in stages[1]['en'] and len(core_hits[e['condition']])<2:
            core_hits[e['condition']].append(quote)
    context=route_record.get('new_cue_quotes_by_condition',{})
    conditions=[]
    for c in route_record.get('conditions') or core_record['conditions']:
        i=c['condition']
        k=str(i)
        core_condition=next((x.get('finding') for x in core_record['conditions'] if x['condition']==i),None)
        conditions.append({'id':i,'criterion_zh':c['condition_zh'],
                           'route_finding':c['finding'],'core_finding':core_condition,
                           'core_quotes_en':core_hits[i],'context_quotes':context.get(k,[])[:3]})
    return {'source_row_number':route['source_row_number'],'route_id':route['id'],
            'P':route['P'],'stage_evidence_ids':[s['id'] for s in stages],
            'source_B':route['B'],'source_C':route['C'],'A_evidence':a_evidence(stages),
            'B_assessment_scope':scope,'B_core_grade':core_record.get('grade'),
            'B_route_grade':route_record.get('grade'),'B_conditions':conditions,
            'B_review_reason_zh':route_record.get('reason_zh') or core_record.get('reason_zh'),
            'missing_B_conditions_zh':route_record.get('conditions_to_establish_in_adaptation',[]),
            'B_conflicts_zh':route_record.get('source_conflicts_to_resolve_in_adaptation',[]),
            'C_evidence':ending_evidence(stages[2],route['C']),
            'engine_exact_text':route['engine_exact_text']}
