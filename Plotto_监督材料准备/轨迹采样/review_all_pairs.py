"""Attach task-specific semantic evidence to every exported T1–T8 pair."""

import argparse
from collections import Counter
import csv
from functools import lru_cache
import gzip
from itertools import product
import json
from pathlib import Path

from export_pairs_json import EXPORT
from enumerate_pairs import stage_key
from sample_routes import OUT
from semantic_components import (
    BATCH3, encode_texts, make_route, make_stage, source_evidence,
)


DEST = OUT / '全量语义分析'
POSITIONS = {s:i for i,s in enumerate(('lead_up','main_conflict','carry_on'))}
ORDINARY_C = {'supported','cues'}
T2_ENDS = {
    '53':'原文有爱人死亡及长期悲恸。让相爱和丧失构成主人公同一条行动线。',
    '438':'丈夫藏匿并假装死亡，先写这种欺骗怎样给恋情带来灾难。',
    '557a':'主人公因合谋死亡。写清婚姻冲突如何引发这场报复。',
    '557b':'原配与人私奔后发生致命车祸。交代原配出走同前段恋情的关系。',
    '400':'原配离开丈夫后发现 A 另有爱人。若以 C4 为目标，写清她实际承受的代价。',
    '418':'女方明确认识到出走有误。取 C10 时用这个具体纠错，取 C4 时还需明显灾难。',
    '321b':'父母将主人公送走，原文是让他考虑。共同 C10 需写出他认清了什么错误。',
}
FOLLOWUPS = {
    'T1':'两版采用同一个主人公、核心动机和结局。时代或题材变化按引用保留必要媒介、约束和因果。',
    'T2':'只监督恋情开始时的 A2 正反，B、C 的共同目标用成文证据落实。',
    'T3':'保留共同起点及结果。让各自的核心机制实际改变人物决定并主导全篇。',
    'T4':'保持前置和核心的冲突，让两个不同结局都能由共同冲突走到。多重 C 按最后结果选择。',
    'T5':'核实共同 A、B、C。按实际变动位置监督 P，原文相同的阶段继续共享 P。',
    'T6':'核实两个核心独立片段均有共同 b，再比较施动者、目的、行动和结果的细机制。',
    'T7':'只建立目标局部 P 正关系。根据两边上下文分别绑定角色、保留目标的必要因果。',
    'T8':'保持共同人物关系、场景和前后段，只让选中的机制变化；其余影响记录为写作控制项。',
}


def array(path):
    op = gzip.open if path.suffix=='.gz' else open
    with op(path,'rt',encoding='utf-8') as f:
        assert next(f)=='[\n'
        for line in f:
            if line==']\n':
                return
            yield json.loads(line.rstrip().rstrip(','))
        raise ValueError(path)


def dump_line(stream, record):
    stream.write(json.dumps(record,ensure_ascii=False,separators=(',',':'))+'\n')


def write_jsonl(path, records):
    with path.open('w',encoding='utf-8') as f:
        for record in records:
            dump_line(f,record)


def close_reviews():
    seeds={}
    t3_reviews={}
    for item in array(EXPORT/'已审阅样例.json'):
        task=item['group_id'].split('-')[0]
        left,right=(item[s]['strict_row_numbers'][0] for s in ('left','right'))
        seeds[task,min(left,right),max(left,right)]=item['adaptation_check_zh']
    examples=json.loads((OUT/'T1-T8_轨迹审阅样例.json').read_text())
    for item in examples:
        left,right=(item[s]['source_row_number'] for s in ('left','right'))
        seeds[item['type'],min(left,right),max(left,right)]=item['change_and_review_zh']
    with (BATCH3/'reviewed_B_contrasts.jsonl').open() as stream:
        for line in stream:
            item=json.loads(line)
            left,right=(item[s]['strict_row_numbers'][0] for s in ('left','right'))
            key=(min(left,right),max(left,right))
            seeds['T3',*key]=item['conditions_zh']
            t3_reviews[key]=item
    with (OUT/'T8_全量判读.tsv').open() as stream:
        t8={(int(a['left']),int(a['right'])):a for a in csv.DictReader(stream,delimiter='\t')}
    assert len(t8)==40
    return seeds,t8,t3_reviews


def common_a2(left,right):
    return left['explicit_A2_opening_signal'] and right['explicit_A2_opening_signal']


def outcome_pairs(left,right):
    choices=[]
    for (a,x),(b,y) in product(left['C_evidence'].items(),right['C_evidence'].items()):
        if a!=b and not (a in right['C_evidence'] and b in left['C_evidence']):
            score=sum(2 if c['state']=='supported' else 1 if c['state']=='cues' else 0 for c in (x,y))
            choices.append((score,a,b))
    return max(choices,default=(0,None,None))


def shared_outcomes(left,right,c_list):
    return [c for c in c_list if left['C_evidence'][c]['state'] in ORDINARY_C
            and right['C_evidence'][c]['state'] in ORDINARY_C]


def b_grade(route):
    return route['B_route_grade'] or route['B_core_grade']


def core_has_cues(route):
    conditions=route['B_conditions']
    return bool(conditions) and all(c['core_quotes_en'] or c['core_finding']=='supported' for c in conditions)


def route_bridge(route):
    if not route['engine_exact_text']:
        return '写作采用原书规定的有效选段；生成器保留了需省略的括号情节。'
    return None


def assess(task,pair,left,right,stages,comparison,seeds,t8,t3_reviews):
    a,b=left['source_row_number'],right['source_row_number']
    x,y=left['stage_evidence_ids'],right['stage_evidence_ids']
    human=seeds.get((task,min(a,b),max(a,b)))
    common_c=pair.get('shared_C_indices',[])
    shared_c=shared_outcomes(left,right,common_c)
    both_b=b_grade(left)==b_grade(right)=='sufficient'
    both_have_local_cues=left['all_core_B_condition_cues'] and right['all_core_B_condition_cues']
    has_reviewed_b_gap='insufficient' in (b_grade(left),b_grade(right))
    same_a=common_a2(left,right)
    result={'left_row':a,'right_row':b,'status':'adapt','method':'assembled_evidence'}
    if human:
        result['review_note_zh']=human
        result['method']='reused_or_new_close_reading'

    if task=='T1':
        assert a==b
        result.update(status='prioritize' if not route_bridge(left) else 'adapt',method='exact_effective_text',
                      target={'same_P':x,'same_structure':True},
                      stage_requirements={'roles':True,'action_motivation_causality':True})
        if stages[x[2]]['P']=='58b' and left['C_evidence'].get(4,{}).get('state')=='needs_detail':
            result.update(status='adapt',review_note_zh='两版都保留虚构未婚夫、自买戒指和登报；共同 C4 需要同样的成文后果。')
    elif task=='T2':
        result.update(method='close_reading_of_all_distinct_routes',A2=[True,False],
                      target={'same_B':left['source_B'],'same_C':common_c},
                      left_condition_zh=T2_ENDS[left['P'][2]],right_condition_zh=T2_ENDS[right['P'][2]])
        if left['P'][2] in ('557a','557b') and right['P'][2]=='53':
            result['status']='prioritize'
        if right['P'][1]=='119':
            result['role_binding_zh']='右侧 119 用 A-2 表示女方丈夫，前后段用 A-8；如实绑定为同一丈夫，另保留他是 A 的好友。'
        if left['P'][2]=='321b':
            result['left_role_binding_zh']='左侧 A 仍有原配；保留婚姻义务并交代他为何仍向往另一段婚姻。'
    elif task=='T3':
        rel=comparison(x[1],y[1])
        result.update(core_comparison=rel['id'],target={'same_A2_cues':same_a,'different_source_B':[left['source_B'],right['source_B']],
                                                        'same_C':common_c,'C_with_evidence_cues':shared_c})
        review=t3_reviews.get((min(a,b),max(a,b)))
        reviewed_fixed_ac = (review is not None
                             and review['use_status']=='outline_pilot_needs_small_bridge'
                             and all(r['C_evidence'].get(review['C'],{}).get('state')=='supported'
                                     for r in (left,right)))
        if review is not None:
            result['outline_review_id']=review['id']
            result['target']['reviewed_A_goal']=review['A']
            result['target']['reviewed_C_goal']=review['C']
            result['reviewed_AC_basis_zh']=review['shared_AC_zh']
        if rel['reviewed_relation'] in ('equivalent','partial_overlap','consecutive_stages'):
            result['status']='boundary'
        elif both_b and (reviewed_fixed_ac or (same_a and shared_c and rel['reviewed_relation']=='different_mechanism')):
            result['status']='prioritize'
    elif task=='T4':
        _,c,d=outcome_pairs(left,right)
        rel=comparison(x[2],y[2])
        result.update(ending_comparison=rel['id'],target={'same_opening_and_core':x[:2],
                      'suggested_C_indices':[c,d],'indices_overlap':bool(set(left['source_C'])&set(right['source_C'])-{15})})
        if rel['reviewed_relation']=='equivalent':
            result['status']='boundary'
        elif (c is not None and left['C_evidence'][c]['state'] in ORDINARY_C
              and right['C_evidence'][d]['state'] in ORDINARY_C):
            result['status']='prioritize'
    elif task=='T5':
        changing=[i for i in range(3) if x[i]!=y[i]]
        result.update(target={'same_A2_cues':same_a,'same_source_B':left['source_B'],
                              'same_C_indices':common_c,'C_with_evidence_cues':shared_c,
                              'changed_positions':changing})
        if x[1]!=y[1]:
            result['core_comparison']=comparison(x[1],y[1])['id']
        if (both_b or both_have_local_cues) and not has_reviewed_b_gap and shared_c and same_a and x[1]!=y[1]:
            result['status']='prioritize'
    elif task=='T6':
        rel=comparison(x[1],y[1])
        result.update(core_comparison=rel['id'],target={'shared_local_b_goal':left['source_B'],
                    'both_cores_have_B_cues':both_have_local_cues})
        if rel['reviewed_relation'] in ('equivalent','partial_overlap','consecutive_stages','undetermined'):
            result['status']='boundary'
        elif (left['B_core_grade']==right['B_core_grade']=='sufficient'
              and (rel['reviewed_relation']=='different_mechanism' or human)):
            result['status']='prioritize'
        elif rel['similarity']>=0.82 and not rel['reviewed_relation']:
            result['close_neighbor_review_priority']=True
    elif task=='T7':
        j,k=(POSITIONS[pair[s]] for s in ('left_position','right_position'))
        assert x[j]==y[k],(a,b,pair)
        result.update(method='exact_effective_text',status='prioritize',
                      target={'shared_P':pair['P'],'stage_evidence_id':x[j],'positions':[j,k], 'local_P_positive':True})
    elif task=='T8':
        note=t8[a,b]
        result.update(status=note['status'],method='new_close_reading',review_note_zh=note['reason_zh'],
                      core_comparison=comparison(x[1],y[1])['id'],
                      target={'same_flanks':[x[0],x[2]],'local_relation':note['relation']})
    if human and task in ('T4','T5','T6') and result['status']!='boundary':
        result['status']='prioritize'
    for label,route in (('left',left),('right',right)):
        if bridge:=route_bridge(route):
            result[label+'_source_use_zh']=bridge
    return result


def run(model):
    DEST.mkdir(exist_ok=True)
    manifest=json.loads((EXPORT/'索引.json').read_text())
    raw_routes=list(array(EXPORT/'轨迹中英原文.json.gz'))
    cores,paths,relations,mechanisms=source_evidence()
    stages={}
    ids={}
    routes={}
    for source in raw_routes:
        route_stages=[]
        for stage in source['stages']:
            key=stage_key(stage)
            if key not in ids:
                number=len(ids)+1
                ids[key]=number
                stages[number]=make_stage(number,stage,cores,mechanisms)
            route_stages.append(stages[ids[key]])
        rt=make_route(source,route_stages,cores[source['core']],paths[source['id']])
        rt['explicit_A2_opening_signal']={q['value'] for q in rt['A_evidence'].get(2,[])}=={True}
        rt['all_core_B_condition_cues']=core_has_cues(rt)
        routes[rt['source_row_number']]=rt
    write_jsonl(DEST/'阶段语义证据.jsonl',stages.values())
    write_jsonl(DEST/'轨迹ABC证据.jsonl',routes.values())
    print(f'路由证据 {len(routes)}，有效阶段证据 {len(stages)}。正在计算阶段语义相似度。',flush=True)
    vectors=encode_texts([stage['en'] for stage in stages.values()],model)
    seeds,t8,t3_reviews=close_reviews()
    stats={}
    relation_file=DEST/'机制对比证据.jsonl.gz'
    with gzip.open(relation_file,'wt',encoding='utf-8',compresslevel=3) as evidence:
        @lru_cache(maxsize=None)
        def compare(a,b):
            x,y=stages[a],stages[b]
            s1,s2=(set(s['automated_semantic_quotes']) for s in (x,y))
            prior=relations.get(frozenset((x['P'],y['P']))) if x['exact_full_source'] and y['exact_full_source'] else None
            result={'id':f'{a}:{b}','stage_ids':[a,b],'P':[x['P'],y['P']],
                    'shared_signals':sorted(s1&s2),'left_signals_only':sorted(s1-s2),'right_signals_only':sorted(s2-s1),
                    'left_roles_only':sorted(set(x['roles'])-set(y['roles'])),
                    'right_roles_only':sorted(set(y['roles'])-set(x['roles'])),
                    'similarity':round(float(vectors[a-1]@vectors[b-1]),4),
                    'reviewed_relation':prior['relation'] if prior else None,
                    'reviewed_reason_zh':prior.get('evidence_zh') if prior else None}
            dump_line(evidence,result)
            return result

        def comparison(a,b):
            return compare(*sorted((a,b)))

        for task,record in manifest['tasks'].items():
            count=0
            usage=Counter()
            methods=Counter()
            filename=f'{task}_语义.jsonl.gz' if task in ('T5','T6','T7') else f'{task}_语义.jsonl'
            path=DEST/filename
            op=gzip.open if path.suffix=='.gz' else open
            with op(path,'wt',encoding='utf-8') as file:
                for pair in array(EXPORT/record['file']):
                    left,right=(routes[pair[k]] for k in ('left_row','right_row'))
                    out=assess(task,pair,left,right,stages,comparison,seeds,t8,t3_reviews)
                    dump_line(file,out)
                    usage[out['status']]+=1
                    methods[out['method']]+=1
                    count+=1
            assert count==record['count'],task
            stats[task]={'file':filename,'count':count,'disposition_counts':dict(usage),'methods':dict(methods)}
            print(task,count,dict(usage),flush=True)
        comparisons=compare.cache_info().currsize
    summary={'scope':'outline_pair_semantic_analysis','total_records':sum(x['count'] for x in stats.values()),
             'route_count':len(routes),'effective_stage_count':len(stages),'distinct_stage_comparisons':comparisons,
             'tasks':stats,'writing_checks_zh':FOLLOWUPS,
             'status_zh':{'prioritize':'优先试写或使用局部关系；正文在相应维度验收。',
                          'adapt':'保留；结合原文证据补因果、角色关系或目标条件。',
                          'boundary':'保留作边界样本；先处理语义重叠、阶段关系或固定条件。'},
             'evidence_joins':{'left_row/right_row':'轨迹ABC证据.jsonl 的 source_row_number',
                               'stage_evidence_ids':'阶段语义证据.jsonl 的 id',
                               'core_comparison/ending_comparison':'机制对比证据.jsonl.gz 的 id'},
             'method_zh':{'exact_effective_text':'按完整实际生效文本和角色操作复用目标结构。',
                          'new_close_reading':'本轮逐对读原文。',
                          'close_reading_of_all_distinct_routes':'组合所涉及的全部不同轨迹均逐条读原文。',
                          'reused_or_new_close_reading':'已有或本轮的证据性判读。',
                          'assembled_evidence':'复用已判成分，合并每条链的角色、动作和 A/B/C 文本线索。自动线索需结合正文。'},
             'similarity_role_zh':'MiniLM 只提示近邻；语义等价或机制不同的既有结论取逐对判读。'}
    assert summary['total_records']==manifest['total_combination_records']
    (DEST/'索引.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--model',type=Path,required=True)
    run(cli.parse_args().model)
