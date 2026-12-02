#!/usr/bin/env python3
"""Validate bundled exam structure, JS parity and the listening timeline."""
from collections import Counter,defaultdict
from pathlib import Path
import argparse,json,math,re,subprocess
from add_pack import validate_pack, PACK_WRAPPER, parse_json
from release_qa_v151.continuous_contract import RATE, SILENCE_ROLES, at48, geometry, timeline
from release_qa_v151.group_layout import (require_contiguous_groups, require_part7_layout,
                                          require_physical_part7_documents,
                                          uses_physical_part7_layout, uses_source_document_count)

COUNTS={1:6,2:25,3:39,4:30,5:30,6:16,7:54}

def check(condition, message):
    if not condition:
        raise ValueError(message)

def load_json(path):
    return parse_json(path.read_text(encoding='utf-8'),str(path))

def duration_for(root, ref, durations):
    if ref not in durations:
        path=(root/ref).resolve()
        check(path.is_relative_to(root/'audio') and path.is_file(),f'Missing or unsafe audio: {ref}')
        d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(path)],text=True))
        check(d>0 and math.isfinite(d),f'Invalid audio: {ref}')
        durations[ref]=d
    return durations[ref]

def source_document_count(authoring, test_id, group):
    gid=group['id']
    path=authoring/test_id/'groups'/gid/'group.json'
    check(path.is_file(),f'{gid}: missing Part 7 authoring record: {path}')
    source=load_json(path)
    check(isinstance(source,dict) and all(source.get(key)==group[key]
          for key in ('id','testId','part','passage','passageZh')),
          f'{gid}: Part 7 authoring record differs from candidate')
    if uses_physical_part7_layout(test_id):
        count=require_physical_part7_documents(source,check)
        check('documents' not in group or group['documents']==source['documents'],
              f'{gid}: candidate documents differ from authoring record')
    else:
        count=source.get('documentCount')
    check('documentCount' not in group or (type(group['documentCount']) is int
          and group['documentCount']==count),
          f'{gid}: candidate documentCount differs from authoring record')
    return count


def validate_group_layout(pack, filename, authoring):
    def layout_check(condition, message):
        check(condition, f'{filename}: {message}')

    by=require_contiguous_groups(pack['questions'],layout_check)
    test_id=pack['testId']
    if uses_source_document_count(test_id):
        strict_physical=uses_physical_part7_layout(test_id)
        require_part7_layout(pack['groups'],by,
                             lambda row: source_document_count(authoring,test_id,row),layout_check,
                             require_ten_singles=strict_physical)
    else:
        # Preserve the existing historical format check without new metadata.
        passages=Counter()
        for row in pack['groups']:
            if row['part']!=7:
                continue
            gid=row['id']
            n=max(1,len(re.findall(r'(?m)^DOCUMENT [1-3]\b',row['passage'])))
            check(n in (1,2,3),f'{gid}: wrong passage count')
            passages[n]+=len(by[gid])
            if n>1:
                check(len(by[gid])==5,f'{gid}: each multiple passage group has 5 questions')
        layout_check(passages=={1:29,2:10,3:15},f'wrong single/double/triple: {passages}')
    return by


def exam(root,filename,durations,allow_no_plan,authoring=None):
    p=load_json(filename)
    match=PACK_WRAPPER.fullmatch(filename.with_suffix('.js').read_text(encoding='utf-8'))
    check(match is not None and json.loads(match[1])==p,f'{filename.name}: JSON and JS differ')
    ids=validate_pack(p,root)
    g={x['id']:x for x in p['groups']}
    q=sorted(p['questions'],key=lambda x:x['number'])
    check(Counter(x['part'] for x in q)==COUNTS,f'{filename.name}: wrong Part counts')
    check([x['number'] for x in q]==list(range(1,201)),f'{filename.name}: non-contiguous numbering')
    check([x['part'] for x in q]==sorted(x['part'] for x in q),f'{filename.name}: questions out of section order')
    by=validate_group_layout(p,filename.name,authoring or root/'authoring')
    for part,cnt,length in [(1,6,1),(2,25,1),(3,13,3),(4,10,3),(6,4,4)]:
        rows=[(gid,x) for gid,x in g.items() if x['part']==part]
        check(len(rows)==cnt and all(len(by[gid])==length for gid,_ in rows),f'{filename.name}: wrong group sizing in Part {part}')
    check(not any(x.get('groupId') for x in q if x['part']==5),f'{filename.name}: Part 5 must be independent')
    archived=p.get('legacyQuestions',[])
    active={x['number']:x for x in q}
    for x in archived:
        other=active[x['number']]
        check(x['id'] not in ids and x['groupId']==other['groupId'] and x['part']==other['part'],f'{x["id"]}: invalid compatibility question')
        ids.add(x['id'])
    for gid,grp in g.items():
        if grp['part']>4:continue
        end=grp.get('audioEnd'); start=grp.get('audioStart')
        if end is not None or start is not None:
            d=duration_for(root,grp['audio'],durations)
            check(0<=start<end<=d+.12 and abs(end-start-grp['duration'])<.04,f'{gid}: invalid practice audio range')
    plan=p.get('listeningPlan')
    if not plan and allow_no_plan:return ids
    check(bool(plan and plan.get('frames')),f'{filename.name}: missing formal audio plan')
    check(plan.get('testId')==p['testId'],f'{filename.name}: formal plan exam mismatch')
    total,_=timeline(plan)
    group_geometry=geometry(plan,p['testId'])
    order=[]
    frames_by_group=defaultdict(list)
    for frame in plan['frames']:
        gid=frame['groupId']
        check(gid in g and frame.get('part')==g[gid]['part']<5,f'{gid}: bad audio frame ownership')
        if not order or gid!=order[-1]:order.append(gid)
        frames_by_group[gid].append(frame)
        d=frame['duration']
        kind=frame.get('kind'); role=frame.get('role')
        check(d<180 and kind in ('audio','silence'),f'{gid}: invalid frame duration/kind: {d}')
        if kind=='silence':
            check(role in SILENCE_ROLES,f'{gid}: unknown formal silence purpose')
            check(frame.get('src') is None,f'{gid}: formal silence must not reference separate media')
            check(role=='answer' or frame.get('questionId') is None,
                  f'{gid}: non-answer silence may not claim an answer slot')
        else:
            check(role!='answer',f'{gid}: answer window is not silence')
        if frame.get('src'):
            actual=duration_for(root,frame['src'],durations)
            start=frame.get('start',0); end=frame.get('end',start+d)
            check(0<=start<end<=actual+.15 and abs(end-start-d)<.15,f'{gid}: invalid source range {frame}')
    expected=list(dict.fromkeys(x['groupId'] for x in q if x['part']<5))
    check(order==expected,f'{filename.name}: wrong group playback order')
    direction_parts=[]
    # Current authoring puts an exact two-second lead before each Part direction.
    # Older releases keep their existing contract rather than being retrofitted.
    test_id=p['testId']
    current_round=re.fullmatch(r'test-([0-9]{2,})',test_id)
    exact_direction_validation=(test_id in ('test-13','test-15')
                                or (current_round is not None and int(current_round[1])>=16))
    if exact_direction_validation:
        first_group_by_part={}
        for gid in expected:
            first_group_by_part.setdefault(g[gid]['part'],gid)
        check(set(group_geometry)==set(expected),f'{filename.name}: missing exact continuous group geometry')
    for gid in order:
        f=frames_by_group[gid]
        roles=Counter(x['role'] for x in f)
        nums=[x['id'] for x in by[gid]]
        check(roles.get('passage')==1 and roles.get('answer')==len(nums),f'{gid}: passage/answer window mismatch')
        check([x.get('questionId') for x in f if x['role']=='answer']==nums,f'{gid}: answer window wrong questions')
        if g[gid]['part']>=3:
            check([x.get('questionId') for x in f if x['role'] in ('question','question-cue') or (x['role']=='cue' and x.get('questionId'))]==nums,f'{gid}: missing or misplaced spoken stems')
        if exact_direction_validation:
            part=g[gid]['part']
            section_start=gid==first_group_by_part[part]
            check(roles['direction']==int(section_start),
                  f'{gid}: Part {part} direction must occur just once at its first group')
            if section_start:
                media=group_geometry[gid]
                first=f[0]
                local=media['frames']
                check(first['kind']=='silence' and first['role']==('intro' if part==1 else 'gap')
                      and first.get('src') is None and first.get('questionId') is None
                      and (local[0]['start'],local[0]['end'])==(0,2*RATE),
                      f'{gid}: invalid exact two-second leading silence for Part {part}')
                if part==1:
                    check(len(f)>2 and f[1]['kind']=='audio' and f[1]['role']=='intro',
                          f'{gid}: missing formal listening opening')
                idx=2 if part==1 else 1
                direction=f[idx]
                edge=local[idx]
                check(direction['kind']=='audio' and direction['role']=='direction'
                      and direction.get('questionId') is None and direction.get('src')==media['src']
                      and direction.get('start') is not None and direction.get('end') is not None
                      and at48(direction['start'])==edge['start'] and at48(direction['end'])==edge['end'],
                      f'{gid}: Part direction wrong asset, phase or local sample interval')
        if 'direction' in roles:
            if not exact_direction_validation:
                check(roles['direction']==1 and next((t for t in f if t['role']!='intro'),{}).get('role')=='direction',f'{gid}: bad part direction')
            direction_parts.append(g[gid]['part'])
    check(direction_parts==[1,2,3,4],f'{filename.name}: incorrect section directions')
    print(f'{p["testId"]}: 200 questions; {len(order)} listening groups; {len(plan["frames"])} frames; {total/RATE:.3f}s; {len(archived)} archived IDs retained.')
    return ids

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--site',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--authoring',type=Path,
                        help='source root for Part 7 group documentCount for Test 10+ (default: SITE/authoring)')
    parser.add_argument('--no-plan',action='store_true',help='allow missing formal manifests during authoring')
    parser.add_argument('packs',nargs='*')
    a=parser.parse_args()
    root=a.site.resolve(); d={}
    seen=set()
    for p in ([(root/'data'/name) for name in a.packs] if a.packs else sorted((root/'data').glob('test-*.json'))):
        ids=exam(root,p,d,a.no_plan,a.authoring)
        check(not(duplicate:=seen&ids),f'Cross-pack ID collision: {duplicate}')
        seen|=ids
    print(f'Verified {len(d)} distinct ranged audio assets.')
