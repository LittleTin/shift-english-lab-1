"""Build a private, unapproved Test 18 normalization projection."""
import argparse,hashlib,json,pathlib,shutil,sys
if not __debug__:raise SystemExit("Run without Python optimization so all pins are checked.")
P=pathlib.Path
cli=argparse.ArgumentParser(description=__doc__)
for arg in ('intake','candidate','build-proof','exam-tools','example-svg','out'):
 cli.add_argument('--'+arg,type=P,required=True)
args=cli.parse_args()
A=args.intake.resolve(strict=True); D=args.candidate.resolve(strict=True)
TOOLS=args.exam_tools.resolve(strict=True); W=args.out.resolve()
if W.exists() or W.is_relative_to(A) or W.is_relative_to(D) or W.is_relative_to(TOOLS):
 raise SystemExit('Use a new output directory outside the input trees.')
W.mkdir(parents=True,exist_ok=False)
H=lambda b:hashlib.sha256(b).hexdigest()
G=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
for n,sha in {'continuous_contract.py':'1886413a0083b649c8f8c75b9da2466d80b1b547','exam_lock.py':'2177e4ea79faa1455a01a3f9317a3ea616e6f4e9','group_layout.py':'f215ef05ca5112b125c8a9bab8b459d8a7b1a615'}.items():assert G((TOOLS/n).read_bytes())==sha,n
assert G(args.example_svg.read_bytes())=='cb6d0b7092acf2e19f0f8c158db80715f91c4527'
sys.path.insert(0,str(TOOLS))
from exam_lock import media_refs,frames48,read_json,WRAPPER
from continuous_contract import geometry,role,owner
S=W/'source'; R=W/'site'; T='test-18'
J=lambda f:read_json(f.read_bytes())
def write(name,obj):
 p=S/name; p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(obj,f,ensure_ascii=False,indent=2,allow_nan=False);f.write('\n')
def copy(source,dest):
 dest.parent.mkdir(parents=True,exist_ok=True)
 with dest.open('xb') as out,source.open('rb') as inp:shutil.copyfileobj(inp,out)
assert not S.exists() and not R.exists()
pb=args.build_proof.read_bytes()
assert H(pb)=='751c4c283edc60cf7a38a0f40c6960ca5ea0906c502961401454eab2c74f5a6a'
p=read_json(pb)
lb=(A/f'authoring/{T}/question-lock.json').read_bytes(); lk=read_json(lb)
assert G(lb)==p['questionLockGitBlob']=='8fdd409267a89c0875bb18949576cc9e51090d7f' and lk['lockVersion']=='t18-q-lock-v2'
pack=J(D/f'data/{T}.json'); plan=pack['listeningPlan']; cont=geometry(plan,T)
assert H((D/f'data/{T}.json').read_bytes())==p['packSha256']=='5b1d91f7532b445f2e239ed60e0ac078794798504de282e6574c11342eaa38b8'
assert read_json(WRAPPER.fullmatch((D/f'data/{T}.js').read_bytes())[1])==pack
maps={}; record={}; idx={}; audits={}
def row(u):return {'url':u,'source':maps[u]['source']}
def auth(z):
 b=(A/z['path']).read_bytes()
 assert (len(b),H(b),G(b))==(z['bytes'],z['sha256'],z['gitBlob']),z['path']
 return b
def add(u,d,path):
 b=(A/path).read_bytes(); assert b==(D/u).read_bytes() and u not in maps
 maps[u]=dict(source=d,bytes=len(b),sha256=H(b))
 copy(A/path,S/d);copy(D/u,R/u)
for kind,m in [('questions',200),('groups',73)]:
 pins={x['path']:x for x in lk[kind]}; aud=[]
 assert len(pins)==len(pack[kind])==m
 for x in pack[kind]:
  path=T+(f"/questions/Q{x['number']:03}/question.json" if kind=='questions' else f"/groups/{x['id']}/group.json")
  raw=auth(pins.pop('authoring/'+path)); old=read_json(raw)
  assert set(old)<=set(x)
  diff={k for k in x if k not in old or old[k]!=x[k]}
  if kind=='questions':assert diff=={'tags'} and 'tags' not in old and x['tags']==[],path
  else:assert diff<={'audioStart','audioEnd','audio','duration','title','titleZh','image','imageAlt','imageAltZh','chartWidthPx'},path
  write(path,x);record[x['id']]=path;aud.append(dict(path=path,lockedSha256=H(raw),lockedGitBlob=G(raw),projectedSha256=H((S/path).read_bytes()),projectedFields=sorted(diff)))
 assert not pins
 idx[kind]=[record[x['id']] for x in pack[kind]];audits[kind]=aud
assert len(p['groups'])==len(cont)==54
for gid,g in p['groups'].items():
 r=(A/f'authoring/{T}/recording/intake-receipts/{gid}.json').read_bytes()
 assert H(r)==g['receiptSha256']; r=read_json(r);assert r['groupId']==gid
 for mode in ('practice','formal'):
  o=g[mode]; u=o['url']; c=r['media'][mode]
  assert o['sha256']==c['sha256'] and o['bytes']==c['bytes'] and H((A/o['path']).read_bytes())==o['sha256']
  target=owner(T,gid,u) if mode=='formal' else o['path'].removeprefix('authoring/')
  add(u,target,o['path'])
viz={z['path']:z for z in lk['visualAssets']};assert len(viz)==10
for path,u in p['visuals'].items():
 assert auth(viz.pop(path))==(D/u).read_bytes()
 pref=str(pathlib.PurePosixPath(path.removeprefix('authoring/')).parent)
 if pref.endswith('/media'):pref=pref[:-6]
 add(u,pref+'/media/'+u,path)
assert not viz
assert set(maps)==set(media_refs(pack))
group={g['id']:g for g in pack['groups']}
for gid,g in group.items():
 urls=set(media_refs(g))
 if gid in cont:urls.add(cont[gid]['src'])
 if urls:write(str(pathlib.PurePosixPath(record[gid]).parent/'media.json'),dict(files=[row(u) for u in sorted(urls)]))
write(T+'/common/media.json',dict(files=[row(plan['formalExample']['image'])]))
for q in pack['questions']:
 g=group.get(q.get('groupId')); gid=g['id'] if g else None
 roles=[dict(url=u,role='question-asset',question=q['id']) for u in sorted(set(media_refs(q)))]
 if g:
  if gid in cont:roles.append(role(cont[gid],gid))
  for u in sorted(set(media_refs(g))):
   if u==g.get('audio'):
    a,b=g['audioStart'],g['audioEnd'];roles.append(dict(url=u,role='practice-audio',group=gid,start=a,end=b,startSample48k=frames48(a),endSample48k=frames48(b)))
   else:roles.append(dict(url=u,role='group-visual',group=gid))
  for i,f in enumerate(plan['frames']):
   if f.get('src') and f['groupId']==gid and f.get('questionId') in (None,q['id']):
    a,b=f['start'],f['end'];roles.append(dict(url=f['src'],role=f['role'],group=gid,question=f.get('questionId'),frame=i,timelineAt=f['at'],start=a,end=b,startSample48k=frames48(a),endSample48k=frames48(b)))
 for x in roles:x['source']=maps[x['url']]['source']
 write(str(pathlib.PurePosixPath(record[q['id']]).parent/'media.json'),dict(files=[row(u) for u in sorted({x['url'] for x in roles})],question=q['id'],groupSource=record.get(gid),roles=roles))
write(T+'/exam.json',dict(version=1,testId=T,keyOrder=list(pack),metadata={k:v for k,v in pack.items() if k not in idx},records=idx))
write('manifest.json',dict(version=1,exams=[T],media=maps))
for e in ('json','js'):copy(D/f'data/{T}.{e}',R/f'data/{T}.{e}')
copy(args.example_svg,R/'assets/scenes/formal-example.svg')
with (W/'projection-proof.json').open('x',encoding='utf-8',newline='\n') as f:json.dump(dict(status='private normalization; no exam lock, acceptance or release',lockSHA256=H(lb),lockGitBlob=G(lb),buildProofSha256=H(pb),packSha256=p['packSha256'],media=maps,records=audits),f,ensure_ascii=False,indent=2);f.write('\n')
