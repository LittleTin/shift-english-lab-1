#!/usr/bin/env python3
"""Read-only source/site verifier and deterministic private exam_lock.py input projection."""
from pathlib import Path
import argparse,hashlib,json,sys,copy,tempfile,os
P=argparse.ArgumentParser()
for k in ('site','base-site','receipt-dir','kit','raw','intake','validator-dir','output','report'):P.add_argument('--'+k,type=Path,required=True)
a=P.parse_args()
sys.path.insert(0,str(a.validator_dir.resolve()))
import exam_lock as e
T='test-11'; AP=f'authoring/{T}/'; V2='44997d8d849178a6bebcf18773870f8e09f01419';D79='d79d1dadc6863990b26bcb725465c05c2c6e8b12'; MAIN='a9745fd6f4c0250dc221a9e6ae4d0e0acc46718c'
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
def exact_raw(r):
 p=r['path'];x=a.kit/'v2'/(r['gitBlob']+'.json')
 b=decode(x).encode() if x.is_file() else e.bytes_at(a.raw,p)
 expected_pin(b,r,p);return b
need(not a.output.exists() and not a.report.exists(),'new output/report required')
need(not a.output.resolve().is_relative_to(a.site.resolve()) and not a.report.resolve().is_relative_to(a.site.resolve()),'strictly private projection and report')
pin=decode(a.kit/'question-lock.connector.json'); b=pin['content'].encode()
need(G(b)==pin['sha']=='3721325048d819ea044e1a6189b25ee8b9e07d42','exact canonical question lock blob')
lock=e.read_json(b)
need(lock['lockVersion']=='t11-ed2-q-lock-v2' and lock['status']=='questions-locked','wrong stage-1 state')
rpack=runtime(f'data/{T}.json');rjs=runtime(f'data/{T}.js')
pack=e.read_json(rpack);js=e.WRAPPER.fullmatch(rjs)
need(js and e.read_json(js[1])==pack,'runtime JSON/JS unequal')
q,gs,plan=e.validate_pack(pack,T); cv=e.geometry(plan,T)
need(len(cv)==54 and plan['totalSamples']==186767001,'wrong independently established d79 geometry')
proof=decode(a.site/'qa-t11-final-runtime.json')
need((proof['canonicalQuestionLock'],proof['mediaCommit'],proof['immutableMain'])==(V2,D79,MAIN),'unexpected candidate pins')
base_json=e.bytes_at(a.base_site,f'data/{T}.json');base_js=e.bytes_at(a.base_site,f'data/{T}.js')
need(proof['finalPaths'][f'data/{T}.json']==H(base_json) and proof['finalPaths'][f'data/{T}.js']==H(base_js),'pinned pre-binding pack bytes')
stemp=e.bytes_at(a.site,'qa-t11-stem-binding.json'); bproof=e.read_json(stemp)
need((H(rpack),H(rjs))==('c9e35578214687b29d68d236dbf3f538e6509978b40f1a571993b51e203753db','cfafec9456bb0402216b7cfcc5309b514b5e50feba550c745d09c4896769865c'),'unexpected final pack bytes')
need((bproof['inputPackSHA256'],bproof['test11JsonSHA256'],bproof['test11JsSHA256'],bproof['totalSamples'],bproof['sampleRate'])==(H(base_json),H(rpack),H(rjs),186767001,48000),'receipt proof pack/sample pins differ')
pre=e.read_json(base_json); edited=copy.deepcopy(pre)
bindrows=bproof['stemBindings']; ids=[q[n-1]['id'] for n in range(32,101)]
need(len(bindrows)==69 and [x['number'] for x in bindrows]==list(range(32,101)) and [x['questionId'] for x in bindrows]==ids,'stem binding coverage/numbers')
mapping={r['questionId']:r for r in bindrows}; ft=plan['frames']; owners={}
for i,f in enumerate(ft):
 if f['role']!='question':continue
 qi=f.get('questionId'); r=mapping[qi]; gid=f['groupId']
 need(qi not in owners and gid==r['group'],'stem owner unique and exact')
 need((e.frames48(f['start']),e.frames48(f['end']),e.frames48(f['at']))==(r['start'],r['end'],r['absoluteStart']),'declared receipt range drift')
 dpath=f'recording/intake-receipts/{gid}.json'
 rpt=a.intake/(AP+dpath)
 rb=e.bytes_at(a.intake,AP+dpath) if rpt.is_file() else e.bytes_at(a.receipt_dir,gid+'.json'); rec=e.read_json(rb)
 need(rec['groupId']==gid and G(rb)==r['receiptGitBlob']==decode(a.intake/'git-path-index.json')[dpath],'lost exact d79 receipt binding')
 need(cv[gid]['start']+r['start']==r['absoluteStart'],'absolute sample provenance')
 need(rec['media']['formal']['sha256']==proof['media'][f['src']]['sha256'],'receipt audio hash does not identify runtime')
 phases=[p for p in rec['formalPhases'] if p['phase']=='question-stem' and p['question']==r['number']]
 need(len(phases)==1,'missing/duplicate question stem in receipt')
 phase=phases[0]
 need((phase['startFrame48k'],phase['endFrame48k'])==(r['start'],r['end']),'receipt phase and runtime range differ')
 need(phase['text']==f"Number {r['number']}. "+q[r['number']-1]['prompt'],'receipt stem differs from locked text')
 bf=edited['listeningPlan']['frames'][i];need('questionId' not in bf and bf['role']=='stem','unexpected old stem id')
 bf['questionId']=qi;bf['role']='question'
 owners[qi]={**r,'receiptCanonicalPath':AP+dpath,'receiptSha256':H(rb),'pcmSha256':phase['pcmSha256']}
need(list(owners)==ids,'final stem coverage/order')
gb={g['id']:g for g in edited['groups']}
altrows=bproof['neutralAlts']
need([x['group'] for x in altrows]==[f't11-ed2-g{i:03}' for i in range(1,7)],'alt coverage')
for r in altrows:
 g=gb[r['group']];n=int(r['group'][-3:]); item=q[n-1]; l=lock['questions'][n-1]
 need(g['part']==1 and 'imageAlt' not in g and r['questionId']==item['id'] and r['imageAlt']==item['imageAlt'] and r['questionGitBlob']==l['gitBlob'],'alt must copy exact existing question accessibility text')
 g['imageAlt']=item['imageAlt']
need(edited==pack,'runtime differs beyond exact 69 stem-ID and six neutral alt projections')
git_media=decode(a.intake/'git-path-index.json')
# The runtime fixture's SHA-256 source-media attestations must match the independently fetched
# path→Git-blob index and, for all 108 files, the corresponding canonical file bytes.
orig={}; asset={}; records={}
for typ,rows in [('questions',q),('groups',gs)]:
 for row,ref in zip(rows,lock[typ],strict=True):
  pb=exact_raw(ref); v=e.read_json(pb);rel=ref['path'].removeprefix('authoring/')
  if typ=='questions' or row['part']>=5:
   need(v==row,f'nonpermitted authoring change: {rel}')
   transform='none (serialization only)'
  else:
   projected=copy.deepcopy(v)
   for x in projected['turns']:
    g=x['speaker'];need(g in ('F','M','female','male'),'unexpected voice gender')
    if 'voice' in x and x['voice'] not in ('female','male'):
     need('modelVoice' not in x or x['modelVoice']==x['voice'],'runtime rewrote ModelVoice');x['modelVoice']=x['voice']
    x['voice']='female' if g in ('F','female') else 'male'
   extra={k:row[k] for k in row.keys()-projected.keys()}
   need(set(extra)<={'duration','audio','audioStart','audioEnd','image','imageAlt','imageAltZh','chartWidthPx'},f'unapproved runtime group keys: {rel}: {list(extra)}')
   need({**projected,**extra}==row,f'nonpermitted listening group text/provenance change: {rel}')
   transform={'addedRuntimeKeys':sorted(extra),'speakerField':'runtime speaker gender; exact model preserved'}
  orig[rel]=row; records[rel]={'canonicalPath':ref['path'],'canonicalCommit':V2,'canonicalGitBlob':G(pb),'canonicalSha256':H(pb),'projectedSha256':H(e.canonical(row)),'transform':transform}
def reg(url,src,bb,gitpath,rev,blob,purpose):
 need(url not in asset,'multiple canonical media candidates '+url)
 need(G(bb)==blob and runtime(url)==bb,'canonical media does not equal playback bytes '+url)
 asset[url]=dict(source=src,bytes=len(bb),sha256=H(bb),canonicalGitPath=gitpath,canonicalCommit=rev,canonicalGitBlob=blob,purpose=purpose)
for gid in cv:
 n=int(gid[-3:]); owner=f'questions/Q{n:03}' if n<=31 else f'groups/{gid}'
 for mode in ('formal','practice'):
  url=f'audio/{mode}-groups/{T}/{gid}.ogg'
  path=f'{owner}/media/{url}'
  blob=git_media[path]; pin=proof['media'][url]; bb=runtime(url)
  direct=a.intake/(AP+path)
  if direct.exists(): need(e.bytes_at(a.intake,AP+path)==bb,'staged bytes mismatch '+url)
  expected_pin(bb,pin,url)
  src=e.continuous_owner(T,gid,url) if mode=='formal' else f'{T}/{path}'
  reg(url,src,bb,AP+path,D79,blob,'continuous group validator owner' if mode=='formal' else 'practice asset')
vrurls=[]
for r in lock['visualAssets']:
 p=r['path'];bb=e.bytes_at(a.raw,p); expected_pin(bb,r,p)
 url='assets/scenes/test-11/'+('formal-example.jpg' if '/unscored-example/' in p else 'q'+p.split('/Q')[-1].split('/')[0]+'.jpg' if '/questions/' in p else 'q061-graphic.jpg' if 'g059' in p else 'q090-graphic.jpg')
 vrurls.append(url)
 owner=p.removeprefix('authoring/').split('/media/',1)[0] if '/media/' in p else T+'/common'
 reg(url,f'{owner}/media/{url}',bb,p,V2,r['gitBlob'],'visual asset')
 common_required=e.REQUIRED_COMMON
need(set(proof['media'])=={u for u in asset if u.startswith('audio/')},'108 audio fixture assets differ')
need(set(proof['visual'])==set(vrurls),'9 visual fixture assets differ')
need(set(asset)==set(e.media_refs(pack)),'media closure diverges')
stand='assets/scenes/formal-example.svg';need(common_required=={stand},'changed validator common dependency')
reg(stand,'common/standalone/'+stand,runtime(stand),stand,MAIN,'cb6d0b7092acf2e19f0f8c158db80715f91c4527','mandatory common standalone validator dependency (scored example is the v2 JPG)')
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
 report=dict(status='private deterministic inventory projection; not release authorization',canonicalQuestionLockCommit=V2,questionLockGitBlob=G(b),mediaCommit=D79,immutableMain=MAIN,packSha256=H(rpack),wrapperSha256=H(rjs),previousPackSha256=H(base_json),formalStemBindingDocumentSha256=H(stemp),formalStemReceiptBindings=owners,lockedNeutralAltBindings=altrows,projectedSemanticAuthoring=records,canonicalAssetBindings=asset,sidecars=inv['checkedQuestionRoleSidecars'],formalSamples48k=plan['totalSamples'],formalGroups=len(cv),runtimePackQuestionCount=len(q),observedPart1MissingAltIds=inv['part1MissingAltIds'],projectionFileHashes={p.relative_to(root).as_posix():H(p.read_bytes()) for p in sorted(root.rglob('*')) if p.is_file()},validatorSha256=H((a.validator_dir/'exam_lock.py').read_bytes()))
 os.rename(root,a.output)
e.output(a.report,e.canonical(report));print(H(a.report.read_bytes()))
