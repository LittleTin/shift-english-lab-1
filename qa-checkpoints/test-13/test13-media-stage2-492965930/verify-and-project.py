#!/usr/bin/env python3
"""Verify immutable Test 13 authoring and exact runtime; create only a local governed lock projection."""
from pathlib import Path
from collections import Counter
import hashlib,json,sys,re
D=Path(__file__).parent; P=D.parent
site=P/'t13-a2333a32-private-browser'; raw=D/'authoring'
sys.path.insert(0,str(Path(sys.argv[1])))
import exam_lock as e
T='test-13'; AP='authoring/test-13/'
media='a2333a3291a0ccb3b26c2fe1e13ffc247a703739'
final='492965930e91a5a9a5c7de86cba3a5422d0140b5'
qcommit='435322e34fa0ab55c31beaccb7ae41852a31b939'
sha=e.sha
def git(b):return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def js(p):return e.read_json(p.read_bytes())
def put(path,o):
 p=D/path;p.parent.mkdir(exist_ok=True,parents=True);p.write_bytes(e.canonical(o))
def require(x,reason):
 if not x:raise ValueError(reason)
pins={AP+x['path']:x for x in js(D/'final-tree.json')};require(len(pins)==458,'final source count')
def read(path):
 b=(D/path).read_bytes();require(git(b)==pins[path]['sha'] and len(b)==pins[path]['size'],path);return b
lockb=read(AP+'question-lock.json');Q=e.read_json(lockb)
proof=js(site/'qa-t13-final-runtime.json')
require((proof['questionLock'],proof['media'],proof['questionLockGitBlob'],Q['lockVersion'])==(qcommit,media,git(lockb),'t13-q-lock-v1'),'original locked source/projection')
for k in ('questions','groups','controls','visualAssets','recordingManuscripts'):
 for r in Q[k]:
  b=read(r['path']);require(sha(b)==r['sha256'] and git(b)==r['gitBlob'],'locked authoring changed '+r['path'])
for p,h in proof['runtimeSha256'].items():
 require(sha((site/p).read_bytes())==h,'native candidate runtime altered '+p)
pack=js(site/'data/test-13.json');qs,gs,plan=e.validate_pack(pack,T); cv=e.geometry(plan,T)
require((len(cv),len(plan['frames']),plan['totalSamples'])==(54,454,201485554),'wrong timeline')
require(len(qs)==200 and len(gs)==73 and Counter(x['difficulty'] for x in qs[:100])==Counter(x['difficulty'] for x in qs[100:])=={'advanced':40,'intermediate':50,'foundation':10},'difficulty')
old=P/'t13-a2333a32-intake'
assets={};mediaReports={};rec_reports={};qmap={q['number']:q for q in qs};gmap={g['id']:g for g in gs}
def mt(url,canonical,projected,sha256):
 b=read(canonical);require((site/url).read_bytes()==b and sha(b)==sha256,'packed bytes changed '+url)
 require(url not in assets and projected.endswith('/'+url),'alias scope')
 assets[url]=dict(source=projected,canonicalPath=canonical,git=git(b),sha=sha(b),bytes=len(b))
for r in Q['visualAssets']:
 p=r['path']
 u=next(u for u,h in proof['visualAssets'].items() if h==r['sha256'])
 owner=('common' if 'unscored-example' in p else p.removeprefix(AP).split('/media/')[0])
 mt(u,p,f'{T}/{owner}/media/{u}',r['sha256'])
require(len(assets)==9,'photo/chart count')
frame=[];answers=[];stems=[];roles=[]
for mm in proof['mediaGroups']:
 gid=mm['group']; g=gmap[gid];z=cv[gid]
 p=AP+f'recording/intake-receipts/{gid}.json';rb=read(p);r=e.read_json(rb)
 oldrb=(old/p).read_bytes()
 require(git(oldrb)==mm['receiptGitBlob'] and sha(oldrb)==mm['receiptSHA256'],gid+' exact old receipt witnesses')
 conv=gid in {'t13-g002','t13-g062','t13-g074','t13-g092'}
 require(rb==(oldrb.replace(b'"testId": "test-13v2"',b'"testId": "test-13"',1) if conv else oldrb),gid+' receipt change beyond metadata')
 require(r['testId']==T and r['groupId']==gid and r['questionLockCommit']==qcommit and r['lockVersion']=='t13-q-lock-v1' and sha(read(r['manuscript']['file']))==r['manuscript']['sha256'],gid+' receipt lineage')
 rec_reports[gid]=dict(path=p,gitBlob=git(rb),sha256=sha(rb),metadataOnly=conv)
 require(mm['startSample']==z['start'],gid+' absolute position')
 mediaReports[gid]={}
 for mode,x in mm['media'].items():
  rr=r['media'][mode]; u=x['src']; source=rr['path']
  require(x['samples']==rr['decodedSamples']==rr['pcmSamples'] and x['sha256']==rr['sha256'] and x['gitBlob']==pins[source]['sha'] and rr['bytes']==x['bytes'],gid+' media inventory')
  proj=e.continuous_owner(T,gid,u) if mode=='formal' else source.removeprefix('authoring/')
  mt(u,source,proj,x['sha256'])
  mediaReports[gid][mode]=dict(source=source,url=u,gitBlob=x['gitBlob'],sha256=x['sha256'],samples48k=x['samples'])
  fs=r[mode+'Phases'];cursor=0
  for a in fs:
   require(a['startFrame48k']==cursor<=a['endFrame48k'],gid+' phase interval');cursor=a['endFrame48k']
  require(cursor==x['samples'] and fs[0]['phase']=='edge-lead' and fs[0]['endFrame48k']==96000 and fs[-1]['phase']=='edge-tail' and cursor-fs[-1]['startFrame48k']==96000,gid+' lead/tail')
  if mode=='practice':
   require([x['phase'] for x in fs]==['edge-lead','shared','edge-tail'] and (g['audio'],g['audioStart'],g['audioEnd'])==(u,0,cursor/48000),gid+' practice timing')
 f=mm['media']['formal'];require(f['samples']==z['size'],gid+' formal media duration')
 ex=False;marks=[]
 for ii,x in enumerate(r['formalPhases']):
  ph=x['phase']; a,b=x['startFrame48k'],x['endFrame48k']
  if a==b:
   require(gid=='t13-g001' and ph==('hide-unscored-example' if ex else 'show-unscored-example'),gid+' example marker')
   marks.append(ph);ex=not ex;continue
  ro={'edge-lead':'intro' if gid=='t13-g001' else 'gap','opening':'intro','part-direction':'direction','question-number':'cue','group-range':'cue','cue-gap':'gap','shared':'passage','question-stem':'question','response':'answer','closing':'closing','edge-tail':'gap'}.get(ph,'example' if ex else None)
  require(ro,gid+' unknown cue'); k='silence' if ph in ('response','edge-lead','edge-tail','cue-gap','unscored-example-wait') else 'audio'
  d=dict(groupId=gid,part=g['part'],at=(z['start']+a)/48000,duration=(b-a)/48000,role=ro,kind=k)
  if k=='audio':d.update(src=f['src'],start=a/48000,end=b/48000)
  if k=='silence' and ex:d.update(role='gap',displayRole='example')
  if gid=='t13-g098' and ph=='edge-tail':d['displayRole']='closing'
  if ph in ('response','question-stem'):
   n=x['question']; refq=qmap[n];require(refq['groupId']==gid,gid+' question ownership');d['questionId']=refq['id']
   if ph=='response':
    require(b-a==(480000 if n==100 else 384000),gid+' response duration');answers.append(n)
   else:
    require(x['text']==f'Number {n}. '+refq['prompt'],gid+' standard locked stems')
    stems.append(n)
  frame.append(d)
 require(not ex and len(marks)==(2 if gid=='t13-g001' else 0),gid+' example closure')
require(frame==plan['frames'] and answers==list(range(1,101)) and stems==list(range(32,101)),'exact projected timeline and item stems')
require(len(assets)==117 and set(assets)==set(e.media_refs(pack)), 'active runtime dependencies')
# Exact authoring->runtime validation. Whitelist only already-reviewed, deterministic projection fields.
allowQ={'tags','graphicRequired'}
allowG={'audioEnd','audioStart','audio','duration','image','imageAlt','imageAltZh','chartWidthPx','graphicLocal'}
chart={68:'t13-g068',95:'t13-g095'}
def same_without(a,b,fields):return {k:v for k,v in a.items() if k not in fields}=={k:v for k,v in b.items() if k not in fields}
for row,r in zip(qs,Q['questions'],strict=True):
 w=e.read_json(read(r['path']));n=row['number']
 require(same_without(w,row,allowQ),'item projection beyond reviewed fields '+str(n))
 require(row['tags']==w.get('tags',[]),'runtime default tags drift')
 require(row.get('graphicRequired')==(True if n in chart else w.get('graphicRequired')), 'graph field '+str(n))
for row,r in zip(gs,Q['groups'],strict=True):
 w=e.read_json(read(r['path']));gid=row['id'];require(same_without(w,row,allowG),'group projection beyond delivery fields '+gid)
 if row['part']==1:
  n=next(q['number'] for q in qs if q.get('groupId')==gid)
  require(row['imageAlt']==f'Photograph for listening question {n}.',gid+' neutral alt')
  require(row['imageAltZh']==f'聽力第 {n} 題的照片。',gid+' neutral alt zh')
 if gid in chart.values():
  br=w['graphicBrief'];require(row['imageAlt']==br['title'] and row['graphicLocal']=={'equivalentEn':br['alt'],'equivalentZh':br['altZh']},gid+' chart localization')
ownerproj=D/'lock-projection'; require(not ownerproj.exists(),'new projection only')
def save(p,v):
 w=ownerproj/p;w.parent.mkdir(exist_ok=True,parents=True);w.write_bytes(e.canonical(v))
for row in qs:save(f'{T}/questions/Q{row["number"]:03}/question.json',row)
for row in gs:save(f'{T}/groups/{row["id"]}/group.json',row)
save(f'{T}/exam.json',dict(testId=T,metadata={k:v for k,v in pack.items() if k not in ('questions','groups')},records=dict(questions=[f'{T}/questions/Q{i:03}/question.json' for i in range(1,201)],groups=[f'{T}/groups/{g["id"]}/group.json' for g in gs])))
seen=set()
for q in qs:
 gid=q.get('groupId');g=gmap.get(gid);rr=[dict(url=u,role='question-asset',question=q['id']) for u in set(e.media_refs(q))]
 if g:
  if gid in cv:rr.append(e.continuous_role(cv[gid],gid))
  for u in sorted(set(e.media_refs(g))):
   if u==g.get('audio'):
    lo,hi=g['audioStart'],g['audioEnd'];rr.append(dict(url=u,role='practice-audio',group=gid,start=lo,end=hi,startSample48k=e.frames48(lo),endSample48k=e.frames48(hi)))
   else:rr.append(dict(url=u,role='group-visual',group=gid))
  for i,f in enumerate(frame):
   if f.get('src') and f['groupId']==gid and f.get('questionId') in (None,q['id']):
    lo,hi=f['start'],f['end'];rr.append(dict(url=f['src'],role=f['role'],group=gid,question=f.get('questionId'),frame=i,timelineAt=f['at'],start=lo,end=hi,startSample48k=e.frames48(lo),endSample48k=e.frames48(hi)))
 for y in rr:y['source']=assets[y['url']]['source']
 files=[dict(url=u,source=assets[u]['source']) for u in sorted({x['url'] for x in rr})];seen.update(x['url'] for x in files)
 save(f'{T}/questions/Q{q["number"]:03}/media.json',dict(files=files,question=q['id'],groupSource=f'{T}/groups/{gid}/group.json' if g else None,roles=rr))
for gid,r in cv.items():
 u=r['src'];save(f'{T}/groups/{gid}/media.json',dict(files=[dict(url=u,source=assets[u]['source'])]))
save(f'{T}/common/media.json',dict(files=[dict(url=u,source=assets[u]['source']) for u in sorted(set(assets)-seen)]))
for u,row in assets.items():
 d=ownerproj/row['source'];d.parent.mkdir(exist_ok=True,parents=True);d.hardlink_to(site/u)
stand='assets/scenes/formal-example.svg'; require(e.REQUIRED_COMMON=={stand},'legacy common baseline')
s=f'common/standalone/{stand}'; f=ownerproj/s;f.parent.mkdir(exist_ok=True,parents=True);f.hardlink_to(site/stand)
save('manifest.json',dict(media={u:dict(source=a['source'],sha256=a['sha']) for u,a in assets.items()},standalone={stand:dict(source=s,sha256=sha(f.read_bytes()),bytes=f.stat().st_size)}))
inv=e.inventory(ownerproj,site,T,check_codec=True)
put('inventory.json',inv)
put('canonical-closure.json',dict(questionLockCommit=qcommit,questionLockSHA256=sha(lockb),bytesChecked=458,receiptCorrectionCommit=final,mediaDelivery=media,formalFrames48k=plan['totalSamples'],recordedStems=stems,scoredResponses=answers,media=mediaReports,receipts=rec_reports,assets=assets,validatedWith=sha(Path(e.__file__).read_bytes()),inventorySha256=sha(e.canonical(inv))))
print('verified inventory',sha(e.canonical(inv)),len(assets),len(rec_reports),len(frame))
