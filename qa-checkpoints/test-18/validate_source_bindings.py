"""Audit the identity and difficulty ledger of a partial Test 18 source checkout."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

TOPICS={'technology','manufacturing','business','daily'}
TIERS={'advanced':70,'intermediate':30,'foundation':0}

def part(n):
    return next(i for i,end in enumerate((0,6,31,70,100,130,146,200)) if n<=end)

def check(root):
    if not (root/'questions').is_dir() or not (root/'groups').is_dir():
        raise ValueError('Use the authoring/test-18 source folder')
    groups={p.parent.name for p in (root/'groups').glob('*/group.json')}
    count={s:Counter({k:0 for k in TIERS}) for s in ['listening','reading']}
    errors=[]; seen={}
    for folder in sorted((root/'questions').iterdir()):
        if not folder.is_dir():continue
        m=re.fullmatch(r'Q(\d{3})',folder.name)
        if m is None or not 1<=int(m[1])<=200:
            errors.append([folder.name,'noncanonical question path']);continue
        n=int(m[1]);p=folder/'question.json'
        try:q=json.loads(p.read_bytes())
        except (OSError,ValueError) as e:
            errors.append([folder.name,str(e)]);continue
        identity=q.get('id','')
        if (q.get('testId')!='test-18' or type(q.get('number')) is not int
                or q['number']!=n or q.get('part')!=part(n)
                or not re.fullmatch(f't18-q{m[1]}(?:-[a-z0-9-]+)?',identity)):
            errors.append([folder.name,'wrong path, test id, part or display number',identity,q.get('number'),q.get('part')])
        if identity in seen:errors.append([folder.name,'duplicate question ID',identity,seen[identity]])
        seen[identity]=folder.name
        if part(n)!=5 and q.get('groupId') not in groups:errors.append([folder.name,'group source missing',q.get('groupId')])
        o=q.get('options');valid='ABC' if part(n)==2 else 'ABCD'
        if (not isinstance(o,list) or [z.get('id') for z in o]!=list(valid)
                or q.get('answer') not in list(valid)
                or any(not isinstance(z.get('text'),str) or not z['text'].strip() for z in o)):
            errors.append([folder.name,'invalid choices or key'])
        if q.get('topic') not in TOPICS:errors.append([folder.name,'invalid topic',q.get('topic')])
        s='listening' if n<=100 else 'reading';tier=q.get('difficulty')
        if tier not in TIERS:errors.append([folder.name,'unknown difficulty',tier])
        else:count[s][tier]+=1
    for s,c in count.items():
        for tier,limit in TIERS.items():
            if c[tier]>limit:errors.append([s,'quota exceeded',tier,c[tier],limit])
    total=sum(c.total() for c in count.values())
    return {'total':total,'groups':len(groups),'sections':count,'errors':errors}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path,default=Path('authoring/test-18'))
    p.add_argument('--complete',action='store_true',help='Require all 200 question paths and exact totals.')
    a=p.parse_args();result=check(a.source)
    if a.complete and (result['total']!=200 or any(c!=TIERS for c in result['sections'].values())):
        result['errors'].append(['incomplete 200-question source or wrong final tier counts'])
    print(json.dumps(result,indent=2,ensure_ascii=False))
    raise SystemExit(bool(result['errors']))
if __name__=='__main__':main()
