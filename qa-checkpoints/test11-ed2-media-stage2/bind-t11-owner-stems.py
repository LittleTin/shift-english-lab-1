from pathlib import Path
import sys,hashlib,json,shutil,os,tempfile,math
from collections import defaultdict
base,dest,lock_connector,old,new,base_tree=map(Path,sys.argv[1:]); assert base.is_dir() and not dest.exists()
H=lambda b:hashlib.sha256(b).hexdigest()
G=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def enc(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))
def check(x,msg):
 if not x:raise ValueError(msg)
app=H((base/'assets/app.js').read_bytes())
check(app=='9985184699c6ea5f25a4c52f28df9692259f7f02ce937f010167f457ad53f7b7','pinned latest tested app')
b=(base/'data/test-11.json').read_bytes()
check(H(b)=='a3c7784da81d09f7b82b7cbd941304983f92c72dd7c3722eaf730e9a2cfcbc7c','exact formal input')
pack=json.loads(b); qs={q['number']:q for q in pack['questions']}
lc=json.load(open(lock_connector));check(G(lc['content'].encode())=='3721325048d819ea044e1a6189b25ee8b9e07d42','lock pin')
lock=json.loads(lc['content']); lr={x['number']:x for x in lock['questions']}
db=(new/'diff.json').read_bytes();check(H(db)=='b61165aee8f60ae63dc6f3bc01201d8ccbfda3fa96fc852b261c27565dc4ee6a','diff pin')
ix=dict(json.loads(db));tree=dict(json.load(open(base_tree)))
records=[];albums=[];by=defaultdict(list)
def sample(sec):
 v=sec*48000;check(math.isfinite(v) and abs(v-round(v))<1e-6,'not sample-exact');return round(v)
for frame in pack['listeningPlan']['frames']:by[frame['groupId']].append(frame)
cursor=0
for gid,frames in by.items():
 rel=f'recording/intake-receipts/{gid}.json'; full='authoring/test-11/'+rel
 wb=(new/full).read_bytes() if full in ix else (old/rel).read_bytes()
 check(G(wb)==ix.get(full,tree[rel]),gid+' receipt Git hash')
 r=json.loads(wb);check(r['groupId']==gid and r['edition']=='t11-ed2',gid+' receipt identity')
 prev=0; p=[]
 for phase in r['formalPhases']:
  a,z=phase['startFrame48k'],phase['endFrame48k']
  check(type(a) is int and type(z) is int and a==prev<=z,gid+' receipt contiguous bound');prev=z
  if a!=z:p.append(phase)
 total=r['media']['formal']['decodedSamples']; check(prev==total and len(p)==len(frames),gid+' phase/frame totals')
 local=[]
 for i,(phase,frame) in enumerate(zip(p,frames,strict=True)):
  a,z=phase['startFrame48k'],phase['endFrame48k']; typ=phase['phase']; 
  check(sample(frame['at'])==cursor+a and sample(frame['duration'])==z-a,gid+' exact absolute range')
  if frame['kind']=='audio':
   check(sample(frame['start'])==a and sample(frame['end'])==z and frame['src']==pack['listeningPlan']['groupAudio'][gid]['src'] and r['media']['formal']['path'].endswith('/media/'+frame['src']),gid+' exact local range/asset')
  if typ=='question-stem':
   n=phase['question']; q=qs[n]; nxt=p[i+1]; af=frames[i+1]
   check(q['part'] in (3,4) and frame['role']=='stem' and frame['kind']=='audio' and 'questionId' not in frame and q['groupId']==gid and q['id']==lr[n]['questionId'],gid+' exact locked stem owner')
   check(nxt['phase']=='response' and nxt['question']==n and nxt['startFrame48k']==z and af['role']=='answer' and af['kind']=='silence' and af['questionId']==q['id'],gid+' adjacent ordered exact answer slot')
   frame.update(role='question',questionId=q['id']);local.append(n)
   records.append(dict(number=n,questionId=q['id'],group=gid,start=a,end=z,absoluteStart=cursor+a,receiptGitBlob=G(wb)))
  elif typ=='response':
   n=phase['question']; check(frame['role']=='answer' and frame['questionId']==qs[n]['id'] and qs[n]['groupId']==gid,gid+' exact response owner')
  else:check(frame['role']!='stem',gid+' receipt role drift')
 if frames[0]['part']>=3:check(local==r['questionNumbers'],gid+' all ordered Qs')
 else:check(not local,gid+' no Part1/2 individual stems')
 cursor+=total
check(cursor==186767001 and [r['number'] for r in records]==list(range(32,101)),'69 stems + exact total')
groups={g['id']:g for g in pack['groups']}
canonical=Path(__file__).parent/'canonical'/'test-11'
for n in range(1,7):
 q=qs[n]; cb=(canonical/f'questions/Q{n:03d}/question.json').read_bytes()
 check(H(cb)==lr[n]['sha256'] and G(cb)==lr[n]['gitBlob'],str(n)+' exact canonical question')
 g=groups[q['groupId']]; alt=json.loads(cb)['imageAlt']
 check(isinstance(alt,str) and alt.strip() and q.get('imageAlt')==alt and g.get('imageAlt') in (None,alt),str(n)+' exact neutral alt')
 g['imageAlt']=alt
 albums.append(dict(group=g['id'],questionId=q['id'],imageAlt=alt,questionGitBlob=G(cb)))
jnew=(enc(pack)+'\n').encode(); js=('window.SHIFT_PACKS=window.SHIFT_PACKS||[];window.SHIFT_PACKS.push('+enc(pack)+');\n').encode()
with tempfile.TemporaryDirectory(dir=dest.parent) as td:
 p=Path(td)/'site';shutil.copytree(base,p,copy_function=os.link)
 for rel,x in [('data/test-11.json',jnew),('data/test-11.js',js)]:
  f=p/rel;f.unlink();f.write_bytes(x)
 f=p/'qa-t11-stem-binding.json'
 f.write_text(json.dumps(dict(status='derived metadata only; native evidence separate',sourceAppSHA256=app,inputPackSHA256=H(b),test11JsonSHA256=H(jnew),test11JsSHA256=H(js),sampleRate=48000,totalSamples=cursor,stemBindings=records,neutralAlts=albums),indent=2)+'\n')
 print(H(f.read_bytes()),H(jnew),H(js))
 os.rename(p,dest)
