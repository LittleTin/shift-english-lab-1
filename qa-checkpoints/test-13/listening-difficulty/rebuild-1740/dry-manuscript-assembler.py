#!/usr/bin/env python3
"""Preflight-only assembler. No synthesis, network, or authoritative question lock."""
import json,pathlib,hashlib,re,uuid,collections,sys
B=pathlib.Path('/workspace/shared')
S=pathlib.Path(sys.argv[1]); OUT=pathlib.Path(sys.argv[2])
P=B/'t13-reading-pinned-60ec'
T='test-13'; PREFIX=f'authoring/{T}/'
UNLOCKED='INTERNAL DRY CANDIDATE ONLY / DO NOT RECORD / DO NOT PUBLISH'
def load(p):return json.loads(pathlib.Path(p).read_bytes())
def body(x):return (json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
def digest(b):return dict(bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),gitBlob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest())
def listing(p,b):return dict(path=p,**digest(b))
def save(p,data):
 f=OUT/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(data)
def precompute(groups, qs):
 return {x['id']:sorted([q for q in qs if q.get('groupId')==x['id']],key=lambda q:q['number']) for x in groups}
R=load(B/'t13-recording-prereqs-provenance-draft.json')
EX=load(B/'t13-unscored-example/formal-example-draft.json')
NS=uuid.UUID('fa3963cb-8585-4191-a84e-08f061ecd026')
actor={(r['group'],r['roleGender'],r['locale']):r['modelVoice'] for r in R['roles']['roleBindings']}
guidance=collections.defaultdict(list)
for r in R['introAndCloseDraft']:guidance[r['group']].append({k:v for k,v in r.items() if k!='group'})
narrator=R['roles']['formalCueNarrator']
def textcue(phase,s,zh=None,**extra):
 return dict(phase=phase,text=s,locale='en-US',modelVoice=narrator,**({'zh':zh} if zh is not None else {}),**extra)
def convert(i):return {('text' if k=='en' else k):v for k,v in i.items() if k!='group'}
def edge(ending):return dict(phase=f'edge-{ending}',frames48k=96000)
def resp(n):return dict(phase='response',frames48k=480000 if n==100 else 384000,question=n)
gap=dict(phase='cue-gap',frames48k=16800);shared=dict(phase='shared',source='speech')
parts=[load(S/f'part-{n}.json') for n in range(1,5)]
lq=sorted([q for p in parts for q in p['questions']],key=lambda q:q['number']);lg=[g for p in parts for g in p['groups']]
assert [q['number'] for q in lq]==list(range(1,101)) and len(lg)==54
rq={f:load(f) for f in (P/'questions').glob('*.json')};rids={q['groupId'] for q in rq.values() if q.get('groupId')};rg={f:load(f) for f in (P/'groups').glob('*.json') if f.stem in rids}
assert len(rq)==100 and len(rg)==19 and {q['number'] for q in rq.values()}==set(range(101,201))
assert len({q['id'] for q in [*lq,*rq.values()]})==200
sections={'listening':dict(collections.Counter(q['difficulty'] for q in lq)),'reading':dict(collections.Counter(q['difficulty'] for q in rq.values()))}
doc_counts=collections.Counter(g.get('documentCount') for g in rg.values() if g['part']==7);assert doc_counts=={1:10,2:2,3:3},doc_counts
qinv=[];ginv=[];assets=[];ms=[];routes=[];roles=set()
for section,pairs in [('listening',[(q,body(q)) for q in lq]),('reading',[(q,f.read_bytes()) for f,q in rq.items()])]:
 for q,by in sorted(pairs,key=lambda v:v[0]['number']):
  p=PREFIX+f"questions/Q{q['number']:03}/question.json";save(p,by)
  qinv.append(dict(**listing(p,by),number=q['number'],questionId=q['id'],revision=q['revision'],uuidv5=str(uuid.uuid5(NS,q['id'])),section=section))
by_group=precompute(lg,lq)
gp={}
for g,by in [*[(x,body(x)) for x in lg],*[(x,p.read_bytes()) for p,x in rg.items()]]:
 p=PREFIX+f"groups/{g['id']}/group.json";save(p,by);rec=listing(p,by);gp[g['id']]=rec
 ginv.append(dict(**rec,groupId=g['id'],part=g['part']))
for q in range(1,7):
 f=pathlib.Path(f'/tmp/shift-t13-photos/t13-g{q:03}.jpg'); raw=f.read_bytes();p=PREFIX+f'questions/Q{q:03}/media/photo.jpg';save(p,raw);assets.append(listing(p,raw))
for g in [68,95]:
 f=pathlib.Path(f'/tmp/shift-t13-g{g:03}.jpg');raw=f.read_bytes();p=PREFIX+f'groups/t13-g{g:03}/media/graphic.jpg';save(p,raw);assets.append(listing(p,raw))
f=B/'t13-unscored-example/photo.jpg';raw=f.read_bytes();assert digest(raw)['sha256']==EX['image']['sha256']
save(EX['image']['path'],raw);assets.append(listing(EX['image']['path'],raw))
sim=[]
for g in sorted(lg,key=lambda x:by_group[x['id']][0]['number']):
 gid=g['id'];pp=g['part'];q=by_group[gid]; ns=[a['number'] for a in q]; assert len(q)==(1 if pp<3 else 3)
 voc={x['speaker']:x for x in g['audioSpeakers']}; speech=[]
 for i,t in enumerate(g['turns'],1):
  v=voc[t['speaker']]; sex=('F' if t.get('voice')=='female' else 'M' if t.get('voice')=='male' else t['speaker'])
  role=(gid,sex,v['locale']);model=actor[role];roles.add(role)
  text=t['text'];zh=t['zh'];alias={}
  if pp in (1,2) and (pp==1 or i>1):
   ix=i-1 if pp==1 else i-2;o=q[0]['options'][ix]; opt=o['id']
   assert re.sub(r'^(?:Option )?[A-D][.．]\s*','',text)==o['text'],(gid,i,text,o['text'])
   s=opt+'. '+o['text'];text=('Option '+s if pp==1 else s);zh=opt+'．'+o['zh'];alias={'canonicalBareLabelText':s}
  speech.append(dict(index=i,speaker=t['speaker'],locale=v['locale'],modelVoice=model,text=text,zh=zh,**alias,**({'gapAfterFrames48k':16800} if i<len(g['turns']) else {})))
 fc=[edge('lead')]+[convert(x) for x in guidance[gid] if x['phase']!='closing']
 if ns[0]==1:fc += [convert(x) for x in EX['orderedPhases']]
 if pp<3:fc += [textcue('question-number',f'Number {ns[0]}.',question=ns[0]),gap,shared,resp(ns[0])]
 else:
  title='conversation' if pp==3 else 'talk'
  if any(a.get('usesGraphic') for a in q):title+=' and graphic'
  fc += [textcue('group-range',f'Questions {ns[0]} through {ns[-1]} refer to the following {title}.'),gap,shared]
  for a in q:fc += [textcue('question-stem',f"Number {a['number']}. {a['prompt']}",a['promptZh'],question=a['number']),resp(a['number'])]
 fc += [convert(x) for x in guidance[gid] if x['phase']=='closing']+[edge('tail')]
 record=dict(id=gid,part=pp,questions=[dict(number=a['number'],id=a['id'],revision=a['revision'],uuidv5=str(uuid.uuid5(NS,a['id']))) for a in q],files={m:f'{gid}/{m}.ogg' for m in ['formal','practice']},source=gp[gid],speech=speech,formal=fc,practice=[edge('lead'),shared,edge('tail')])
 sim.append(record)
 sub=f"questions/Q{ns[0]:03}" if pp<3 else f"groups/{gid}"
 routes.append(dict(group=gid,questionNumbers=ns,formal=PREFIX+f'{sub}/media/audio/formal-groups/{T}/{gid}.ogg',practice=PREFIX+f'{sub}/media/audio/practice-groups/{T}/{gid}.ogg',receipt=PREFIX+f'recording/intake-receipts/{gid}.json',required='exact same-revision owner delivery only after audited question lock'))
assert len(roles)==92 and len(routes)==54 and len(assets)==9
assert [e['question'] for g in sim for e in g['formal'] if e['phase']=='response']==list(range(1,101))
assert [g['id'] for g in sim if any('and graphic' in e.get('text','') for e in g['formal'] if e['phase']=='group-range')]==['t13-g068','t13-g095']
assert [(g['id'],e['frames48k']) for g in sim for e in g['formal'] if e['phase']=='response' and e['frames48k']!=384000]==[('t13-g098',480000)]
for cue in ('opening','show-unscored-example','hide-unscored-example','closing'):
 assert sum(e['phase']==cue for g in sim for e in g['formal'])==1
assert [e['question'] for g in sim for e in g['formal'] if e['phase']=='question-stem']==list(range(32,101))
assert all([e['phase'] for e in g['practice']]==['edge-lead','shared','edge-tail'] for g in sim)
for lo,hi in [(1,31),(32,70),(71,100)]:
 p=PREFIX+f'recording/manuscript-{lo:03}-{hi:03}.json'
 b=body(dict(format=1,test=T,status=UNLOCKED,stage='dry-content-structure',sampleRateHz=48000,groupRange=f'{lo:03}-{hi:03}',groups=[g for g in sim if lo<=g['questions'][0]['number']<=hi]))
 ms.append(listing(p,b));save(p,b)
files={x['path'] for x in [*qinv,*ginv,*assets,*ms]};assert len(files)==len(qinv)+len(ginv)+len(assets)+len(ms)
payload=dict(state=UNLOCKED,sourceStage='read-only dry preflight',tiers=sections,visualOnlyQuestions=[68,95],readingPart7DocumentCounts=dict(doc_counts),questionSources=qinv,scoredGroups=ginv,assets=assets,draftManuscriptFiles=ms,ownerRoutesNotYetAuthorized=routes,releaseChannel='none',sampleRateCheck='nominal only; actual Opus source not available until owner records exact locked version',next='No question lock unless 40/50/10 each, exact independent blind evidence, semantic reviews, content and media path checks complete; no owner handoff before Git readback.')
save('candidate-question-source-index.json',body(payload))
print(json.dumps(dict(tiers=sections,groups=len(ginv),questions=len(qinv),visuals=len(assets),routes=len(routes)*2,manuscripts=len(ms),roleMappings=len(roles)),ensure_ascii=False,indent=2))
