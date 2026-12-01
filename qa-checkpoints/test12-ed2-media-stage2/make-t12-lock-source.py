#!/usr/bin/env python3
"""Checks exact private T12 phase-two projection. Does not generate/sign exam-lock."""
from pathlib import Path
import argparse,hashlib,json,sys,copy,tempfile,os
P=argparse.ArgumentParser()
for k in ('site','kit','raw','intake','delta','prior-proof','validator-dir','output','report'):P.add_argument('--'+k,type=Path,required=True)
a=P.parse_args();sys.path.insert(0,str(a.validator_dir.resolve()))
import exam_lock as e
T='test-12';AP=f'authoring/{T}/';QLOCK='42a459366acd7f35c962ad6e419bb12ea9563d79';PRIOR='94b48117381c433b7fc50c7cc32be358cf9f7c3c';MEDIA='67e5b1a7e37542dfbcf4956aa29e74768770a2e4';MAIN='a9745fd6f4c0250dc221a9e6ae4d0e0acc46718c'
H=e.sha
def G(b):return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def need(x,m):
 if not x:raise ValueError(m)
def decode(p):return e.read_json(p.read_bytes())
def atomic_new(p,b):
 need(not p.exists() and not p.is_symlink(),f'exists: {p}');p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)
def runtime(p):return e.bytes_at(a.site,p)
def expected_pin(b,row,label):need((H(b),G(b),len(b))==(row['sha256'],row['gitBlob'],row.get('bytes',len(b))),label)
need(not a.output.exists() and not a.report.exists(),'new output/report required')
need(all(not p.resolve().is_relative_to(s.resolve()) for p in [a.report,a.output] for s in [a.site,a.raw,a.intake,a.delta]),'strictly private projection')
pin=decode(a.kit/'lock.connector.json'); lockb=pin['content'].encode()
need(G(lockb)==pin['sha']=='c8cb54c8f05fc657ad612440b926d440df008812' and lockb==e.bytes_at(a.intake,AP+'question-lock.json'),'q-lock immutable bytes')
lock=e.read_json(lockb); need(lock['lockVersion']=='t12-ed2-q-lock-v1' and lock['status']=='questions-locked','unexpected authoring lock')
git_media=decode(a.intake/'git-path-index.json')
proof=decode(a.site/'qa-t12-final-runtime.json')
need((proof['questionLock'],proof['media'],proof['priorMedia'],proof['main'])==(QLOCK,MEDIA[:8],PRIOR,MAIN),'wrong scope')
diffb=(a.delta/'diff.json').read_bytes();need(H(diffb)==proof['diffSHA256']=='3d7bc851b69a087eb63e70fa6d1e1aa5394837241a2c17be7e83335dae73826d','exact media overlay scope')
diff=dict(e.read_json(diffb)); need(len(diff)==14 and sum(p.endswith('.ogg') for p in diff)==9,'nine media/five receipts required')
priorb=a.prior_proof.read_bytes();need(H(priorb)=='4240d6145efbce722d26a5d83c639613f0b4cd28f088838f2d008ae78de7d72f','exact R3 previous 108 provenance');priorproof=e.read_json(priorb)
used=set()
def intake(p):
 b=e.bytes_at(a.delta if p in diff else a.intake,p)
 oid=diff[p] if p in diff else git_media[p.removeprefix(AP)]
 need(G(b)==oid,'delta/original Git object mismatches '+p)
 if p in diff: used.add(p)
 return b,oid

rpack=runtime(f'data/{T}.json');rjs=runtime(f'data/{T}.js')
need((H(rpack),H(rjs))==('e6b90300d99858b295bf4053613cd48e8e8e6c8ae99543d7f62d5c2bddd93485','c935cd54c69e2ce9f806aa875939ce39a6b75f23176b6ce9272346b9bfa11a57'),'exact pack and wrapper')
for p,h in proof['runtimeSha256'].items():
 if p.startswith('data/test-12.'):need(H(runtime(p))==h,'fixture parity '+p)
pack=e.read_json(rpack);js=e.WRAPPER.fullmatch(rjs);need(js and e.read_json(js[1])==pack,'runtime JSON/JS unequal')
q,gs,plan=e.validate_pack(pack,T);cv=e.geometry(plan,T)
need((len(cv),plan['totalSamples'],len(plan['frames']))==(54,213544867,454),'media plan size')
need(pack['title']=='Test 12','exam title leak')
metalock=(a.kit/'derived-metadata-review.json').read_bytes()
need(H(metalock)==proof['derivedMetadataReviewSHA256']=='e5aa02e71f7bdec613793401678f121be6977436675dc7b72a7daff1b37d3e6b','reviewed metadata pin')
meta=e.read_json(metalock); gt={r['group']:r['topic'] for r in meta['listeningGroupTopics']}; rt=meta['readingTopicAliases']; alts={r['number']:r for r in meta['neutralPhotoAlt']}
rawb={}
for field in ('questions','groups','controls','visualAssets','recordingManuscripts'):
 for r in lock[field]:
  p=r['path']; b=e.bytes_at(a.raw,p); expected_pin(b,r,p);need(G(b)==git_media[p.removeprefix(AP)],'exact media tree immutable source '+p);rawb[p]=b
def note(u,b,p,ref,role):
 return dict(sha256=H(b),bytes=len(b),canonicalGitPath=p,canonicalGitBlob=G(b),canonicalCommit=ref,purpose=role)
asset={};arch={}
def reg(url,src,b,p,rev,blob,role):
 need(url not in asset and G(b)==blob and runtime(url)==b,'wrong runtime bytes/alias '+url)
 asset[url]={**note(url,b,p,rev,role),'source':src}
for r in lock['visualAssets']:
 p=r['path']; b=rawb[p];gid=None
 if p.endswith('.svg'):
  arch[p]=note(None,b,p,QLOCK,'archived chart SVG; not projected as active media');continue
 if '/questions/' in p:
  n=int(p.split('/Q')[-1].split('/')[0]); name=f'q{n:03}.jpg';owner=f'{T}/questions/Q{n:03}';need(alts[n]['sha256']==H(b),'reviewed alt refers to different photograph')
 elif '/unscored-example/' in p:name='formal-example.jpg';owner=T+'/common'
 else:
  gid=p.split('/groups/')[-1].split('/')[0]; n={'t12-ed2-g059':61,'t12-ed2-g095':96}[gid];name=f'q{n:03}-graphic.jpg';owner=f'{T}/groups/{gid}'
 u=f'assets/scenes/{T}/{name}';need(proof['visualAssets'][u]==H(b),'runtime JPG digest drift')
 reg(u,owner+'/media/'+u,b,p,QLOCK,r['gitBlob'],'active JPG')
need(len(asset)==9 and len(arch)==2,'visual exact counts')
need(not set(arch)&set(e.media_refs(pack)),'archived graphics active')
proofgroups={g['group']:g for g in proof['mediaGroups']}
pgroup={g['id']:g for g in gs}; qn={r['number']:r for r in q}
stems=[]; answers=[];rtframes=[];receipts={}
for gid,geo in cv.items():
 g=pgroup[gid];mp=proofgroups[gid];part=g['part']
 p=AP+f'recording/intake-receipts/{gid}.json';b,oid=intake(p); mr=e.read_json(b)
 need((G(b),H(b),geo['start'])==(mp['receiptGitBlob'],mp['receiptSHA256'],mp['startSample']) and G(b)==oid,'receipt '+gid)
 need(mr['questionLockCommit']==QLOCK and mr['groupId']==gid and H(rawb[mr['manuscript']['file']])==mr['manuscript']['sha256'],'receipt lock lineage')
 receipts[gid]=note(None,b,p,MEDIA,'exact recording intake receipt')
 for mode,m in sorted(mr['media'].items()):
  u=mp['media'][mode]; p=m['path']; bb,oid=intake(p); url=u['src']
  expected_pin(bb,u,url)
  need(m['sha256']==H(bb) and (m['decodedSamples'],m['pcmSamples'])==(u['samples'],u['samples']),'media receipt cadence size '+url)
  src=e.continuous_owner(T,gid,url) if mode=='formal' else p.removeprefix('authoring/')
  reg(url,src,bb,p,MEDIA,oid,'continuous formal' if mode=='formal' else 'practice')
  if p not in diff:
   prior=priorproof['canonicalMedia'][url];need((oid,H(bb),p)==(prior['canonicalGitBlob'],prior['sha256'],prior['canonicalGitPath']),'unchanged proof drift '+url)
   asset[url]['previousProofCommit']=PRIOR
  else: need(url in proof['changedRuntimeAudio'],'unexpected changed audio '+url)
 for mode,phs in [('formal',mr['formalPhases']),('practice',mr['practicePhases'])]:
  prev=0
  for ph in phs:need(ph['startFrame48k']==prev<=ph['endFrame48k'],'phase order '+gid);prev=ph['endFrame48k']
  need(prev==mp['media'][mode]['samples'] and phs[0]['phase']=='edge-lead' and phs[0]['endFrame48k']==96000 and phs[-1]['phase']=='edge-tail' and prev-phs[-1]['startFrame48k']==96000,'phase edge/sample coverage '+gid)
 f=mp['media']['formal'];pr=mp['media']['practice'];need(f['samples']==geo['size'],'continuous count '+gid)
 need((g['audio'],g['audioStart'],g['audioEnd'])==(pr['src'],0,pr['samples']/48000) and [x['phase'] for x in mr['practicePhases']]==['edge-lead','shared','edge-tail'],'practice range '+gid)
 isex=False; show=[]
 for x in mr['formalPhases']:
  s,z=x['startFrame48k'],x['endFrame48k']; ph=x['phase']
  if s==z:
   need(gid=='t12-ed2-g001' and ph==('hide-unscored-example' if isex else 'show-unscored-example'),'invalid visual phase');isex=not isex;show.append(ph);continue
  role={'edge-lead':'intro' if gid=='t12-ed2-g001' else 'gap','opening':'intro','part-direction':'direction','question-number':'cue','group-range':'cue','cue-gap':'gap','shared':'passage','question-stem':'question','response':'answer','closing':'closing','edge-tail':'gap','unscored-example-wait':'gap'}.get(ph,'example' if isex else None);need(role is not None,'unexpected role')
  kind='silence' if ph in ('response','edge-lead','edge-tail','cue-gap','unscored-example-wait') else 'audio'
  o=dict(groupId=gid,part=part,at=(geo['start']+s)/48000,duration=(z-s)/48000,role=role,kind=kind)
  if kind=='audio':o.update(src=f['src'],start=s/48000,end=z/48000)
  if kind=='silence' and isex:o['displayRole']='example'
  if ph=='edge-tail' and gid=='t12-ed2-g098':o['displayRole']='closing'
  if ph in ('response','question-stem'):
   n=x['question'];it=qn[n];need(it['groupId']==gid,'formal owner');o['questionId']=it['id']
   if ph=='question-stem':
    need(x['text']==f'Number {n}. '+it['prompt'],'formal stem and locked question text differ '+str(n))
    stems.append(n)
   else:need(z-s==(480000 if n==100 else 384000),'formal response shape');answers.append(n)
  rtframes.append(o)
 need(not isex and len(show)==(2 if gid=='t12-ed2-g001' else 0),'visual marker coverage')
need(rtframes==plan['frames'] and stems==list(range(32,101)) and answers==list(range(1,101)),'independent receipt->runtime frame bind')
need(used==set(diff) and len([u for u,r in asset.items() if 'previousProofCommit' in r])==99,'complete exactly-bounded transition');need(set(asset)==set(e.media_refs(pack)),'media closure diverges')
stand='assets/scenes/formal-example.svg';need(e.REQUIRED_COMMON=={stand},'changed validator common dependency')
reg(stand,'common/standalone/'+stand,runtime(stand),stand,MAIN,'cb6d0b7092acf2e19f0f8c158db80715f91c4527','required legacy standalone validator dependency, not active T12 feature')
orig={};records={}
for typ,rows in [('questions',q),('groups',gs)]:
 for row,r in zip(rows,lock[typ],strict=True):
  p=r['path']; bb=rawb[p]; x=e.read_json(bb);rel=p.removeprefix('authoring/');part=x['part'];n=x.get('number')
  edits={}
  if typ=='questions':
   if 'tags' not in x:need(n in meta['defaultedEmptyTags'],'unexpected default'); x['tags']=[];edits['tags']='explicit empty default'
   if isinstance(x.get('evidence'),list):
    need(n in meta['evidenceArraysPreservedAndProjectedToLegacyString'] and 'sourceEvidence' not in x,'unknown evidence projection')
    x['sourceEvidence']=x['evidence'];x['evidence']='\n'.join(x['evidence']);edits['evidence']='original sequence preserved separately'
   topic=gt[x['groupId']] if part<=4 else rt.get(x['topic'],x['topic'])
   if x.get('topic')!=topic:edits['topic']=[x.get('topic'),topic];x['topic']=topic
  elif part>=5:
   topic=rt.get(x['topic'],x['topic'])
   if x['topic']!=topic:edits['topic']=[x['topic'],topic];x['topic']=topic
  else:
   gid=x['id'];n=min(z['number'] for z in q if z.get('groupId')==gid);need(gid in gt,'missing topics')
   x['topic']=gt[gid]
   if gid in meta['newGroupTitles']:
    need(not (x.get('title') and x.get('titleZh')),'invented group-title replacement')
    x.setdefault('title',f'Listening group {n}');x.setdefault('titleZh',f'聽力題組 {n}')
   need(x.get('title')==f'Listening group {n}' and x.get('titleZh')==f'聽力題組 {n}','pre-answer title must be neutral '+gid)
   for turn in x['turns']:
    sp=turn['speaker'];need(sp in ('F','M','female','male'),'unknown speaker '+gid);voice=turn.get('voice')
    if voice and voice not in ('female','male'):
     need(turn.get('modelVoice',voice)==voice,'voice model rewritten');turn['modelVoice']=voice
    turn['voice']='female' if sp in ('F','female') else 'male'
   pu=proofgroups[gid]['media']['practice'];x.update(audio=pu['src'],audioStart=0,audioEnd=pu['samples']/48000,duration=pu['samples']/48000)
   if part==1:
    v=alts[n];x.update(image=f'assets/scenes/{T}/q{n:03}.jpg',imageAlt=v['alt'],imageAltZh=v['altZh'])
   if gid in ('t12-ed2-g059','t12-ed2-g095'):
    gn=x['graphic']['questionNumber']; loc=x['graphicLocal'];need(qn[gn]['graphicRequired'] and loc['scopedQuestion']==qn[gn]['id'],'scope')
    x.update(image=f'assets/scenes/{T}/q{gn:03}-graphic.jpg',imageAlt=loc['alt'],imageAltZh=loc['altZh'],chartWidthPx=x['graphic']['chartWidthPx'])
   edits['listeningRuntimeProjection']='neutral title, reviewed category, voice mapping, exact media metadata and applicable neutral visual alternatives'
  need(x==row,'nonpermitted runtime record difference '+rel)
  orig[rel]=row; records[rel]={**note(None,bb,p,QLOCK,'locked bilingual authored record'),'projectionSha256':H(e.canonical(row)),'transforms':edits}
pgroup={g['id']:g for g in gs}
F=plan['frames']
def q_roles(row,g):
 roles=[dict(url=u,role='question-asset',question=row['id']) for u in sorted(set(e.media_refs(row)))]
 if g:
  gid=g['id']
  if gid in cv:roles.append(e.continuous_role(cv[gid],gid))
  for u in sorted(set(e.media_refs(g))):
   if u==g.get('audio'):
    lo,hi=g['audioStart'],g['audioEnd']
    roles.append(dict(url=u,role='practice-audio',group=gid,start=lo,end=hi,startSample48k=e.frames48(lo),endSample48k=e.frames48(hi)))
   else:roles.append(dict(url=u,role='group-visual',group=gid))
  for i,f in enumerate(F):
   if f.get('src') and f['groupId']==gid and f.get('questionId') in (None,row['id']):
    lo,hi=f['start'],f['end']
    roles.append(dict(url=f['src'],role=f['role'],group=gid,question=f.get('questionId'),frame=i,timelineAt=f['at'],start=lo,end=hi,startSample48k=e.frames48(lo),endSample48k=e.frames48(hi)))
 for r in roles:r['source']=asset[r['url']]['source']
 return dict(files=[dict(url=u,source=asset[u]['source']) for u in sorted({r['url'] for r in roles})],question=row['id'],groupSource=f'{T}/groups/{g["id"]}/group.json' if g else None,roles=roles)
with tempfile.TemporaryDirectory(dir=a.output.parent) as td:
 root=Path(td)/'projection';root.mkdir()
 def put(p,v):atomic_new(root/p,e.canonical(v))
 for p,row in orig.items():put(p,row)
 put(f'{T}/exam.json',dict(testId=T,metadata={k:v for k,v in pack.items() if k not in ('questions','groups')},records=dict(questions=[f'{T}/questions/Q{i:03}/question.json' for i in range(1,201)],groups=[f'{T}/groups/{g["id"]}/group.json' for g in gs])))
 seen=set()
 for row in q:
  g=pgroup.get(row.get('groupId'))
  s=q_roles(row,g);put(f'{T}/questions/Q{row["number"]:03}/media.json',s);seen.update(f['url'] for f in s['files'])
 for gid,rr in cv.items():
  u=rr['src'];put(f'{T}/groups/{gid}/media.json',dict(files=[dict(url=u,source=asset[u]['source'])]))
 unreferenced=sorted(set(asset)-seen-{stand})
 put(f'{T}/common/media.json',dict(files=[dict(url=u,source=asset[u]['source']) for u in unreferenced]))
 for url,r in asset.items():atomic_new(root/r['source'],runtime(url))
 put('manifest.json',dict(media={u:dict(source=r['source'],sha256=r['sha256']) for u,r in asset.items() if u!=stand},standalone={stand:{k:asset[stand][k] for k in ('source','sha256','bytes')}}))
 inv=e.inventory(root,a.site,T,check_codec=False)
 report=dict(status='private projection and technical draft only; no acceptance/signing',canonicalQuestionLockCommit=QLOCK,questionLockGitBlob=G(lockb),mediaCommit=MEDIA,priorMediaCommit=PRIOR,priorProjectionReportHash=H(priorb),mediaDiffSha256=H(diffb),changedCanonicalGitPaths=sorted(used),byteIdenticalPriorAudioCount=99,immutableMain=MAIN,packSha256=H(rpack),wrapperSha256=H(rjs),reviewedDerivedMetadataSha256=H(metalock),canonicalRecords=records,canonicalMedia=asset,archivedVisuals=arch,receiptBindings=receipts,sidecars=inv['checkedQuestionRoleSidecars'],sampleCount=plan['totalSamples'],observedPart1MissingAltIds=inv['part1MissingAltIds'],projectionFileHashes={p.relative_to(root).as_posix():H(p.read_bytes()) for p in sorted(root.rglob('*')) if p.is_file()},validatorSha256=H((a.validator_dir/'exam_lock.py').read_bytes()))
 os.rename(root,a.output)
e.output(a.report,e.canonical(report));print(H(a.report.read_bytes()))
