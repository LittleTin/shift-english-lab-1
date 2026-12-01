"""Rebuild the Exact Test 10 v2 acceptance site; no deployment, mutation or TTS."""
from pathlib import Path
import argparse, hashlib, json, re, shutil, subprocess

p=argparse.ArgumentParser()
p.add_argument('--source',type=Path,required=True,help='Work branch snapshot containing the T10 v2 question lock')
p.add_argument('--baseline',type=Path,required=True,help='Static file snapshot of the pinned production commit')
p.add_argument('--out',type=Path,required=True,help='A new private directory outside both inputs')
a=p.parse_args()
src,base,out=(x.resolve() for x in (a.source,a.baseline,a.out))
assert not out.exists() and not out.is_relative_to(src) and not out.is_relative_to(base)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(path):return json.loads(path.read_bytes())
def enc(d):return (json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n').encode()
def put(path,data):
 path.parent.mkdir(parents=True,exist_ok=True)
 path.write_bytes(data)
qa=src/'qa-checkpoints/test10-recovery'; lock=read(src/'authoring/test-10/question-lock.json')
assert lock['lockVersion']=='t10-q-lock-v2'
snap=read(qa/'t10-v2-formal-plan-preflight-2026-12-01.json')
def checked_items(rows):
 result=[]
 for row in rows:
  b=(src/row['path']).read_bytes(); assert sha(b)==row['sha256'],row['path']
  result.append(json.loads(b))
 return result
qs=checked_items(lock['questions']); gs=checked_items(lock['groups'])
assert len(qs)==200 and len(gs)==76
groups={g['id']:g for g in gs}
plan=read(qa/'t10-v2-formal-sample-plan.json')
cur=plan['totalSamples']
assert cur==snap['totalSamples48k'] and len(plan['frames'])==snap['intervalCount']
media={}
for path,row in snap['media'].items():
 f=src/row['source'];assert sha(f.read_bytes())==row['sha256']
 media[path]=f
 if '/practice-groups/' in path:
  d=row['decodedSamples48k']/48000
  groups[Path(path).stem].update(audio=path,audioStart=0,audioEnd=d,duration=d)
assert len(media)==108
for row in lock['images']:
 f=src/row['path'];assert sha(f.read_bytes())==row['sha256']
 media[row['path'].split('/media/',1)[1]]=f
example=lock['formalPresentation']['sample']; f=src/example['path']
assert sha(f.read_bytes())==example['sha256']
media['assets/scenes/test-10/formal-example.jpg']=f
pack={'schemaVersion':1,'testId':'test-10','revision':2,'title':'Test 10','subtitle':'Listening and Reading Practice','questions':qs,'groups':gs,'listeningPlan':plan}
body=enc(pack); wrapper=b'window.SHIFT_PACKS=window.SHIFT_PACKS||[];window.SHIFT_PACKS.push('+body.strip()+b');\n'
assert sha(body)==snap['test10PackSha256'] and sha(wrapper)==snap['test10PackJsSha256']
assert sha((base/'assets/app.js').read_bytes())=='56fbaa11388ac25c7e872eef1e752a470679291b004eea0f8a072bd1676faa0c'
cat=(base/'data/catalog.js').read_text().split('window.SHIFT_CATALOG=',1)[1].split(';',1)[0]
catalog=json.loads(cat)
assert len(catalog['tests'])==9 and all(r['id']!='test-10' for r in catalog['tests'])
catalog['tests'].append(dict(id='test-10',title=pack['title'],subtitle=pack['subtitle'],reading=100,listening=100,path='data/test-10.js',topics=sorted(set(q['topic'] for q in qs))))
catalog=('window.SHIFT_CATALOG='+enc(catalog).strip().decode()+';\nwindow.SHIFT_PACKS=window.SHIFT_PACKS||[];\n').encode()
assert len(media)==117
shutil.copytree(base,out,ignore=shutil.ignore_patterns('.git'))
for patch in (snap['priorExamplePatch'],snap['playbackDisplayPatch']):
 subprocess.run(['patch','-p1','--batch','--forward','--input',str(src/patch)],cwd=out,check=True)
app_sha=sha((out/'assets/app.js').read_bytes()); assert app_sha==snap['candidateAppSha256']
fix=qa/'t10-v2-resume-clock.patch'
if fix.is_file():
 assert sha(fix.read_bytes())=='319c981fe061ef27913e35a5f4dca39e37a730665d29852f84d905196a132464'
 subprocess.run(['patch','-p1','--batch','--forward','--input',str(fix)],cwd=out,check=True)
 app_sha=sha((out/'assets/app.js').read_bytes())
 assert app_sha=='2ba5120de5782a35673d61af0a11f8895106ee3fa726d560baeb8e0d8d3ac6e6'
head=(base/'index.html').read_bytes()
head=re.sub(rb'assets/app\.js\?v=[^"]+',b'assets/app.js?v=app-'+app_sha[:15].encode(),head)
head=re.sub(rb'data/catalog\.js\?v=[^"]+',b'data/catalog.js?v=cat-'+sha(catalog)[:15].encode(),head)
put(out/'index.html',head); put(out/'data/catalog.js',catalog)
put(out/'data/test-10.json',body); put(out/'data/test-10.js',wrapper)
for rel,f in media.items():
 dst=out/rel;assert not dst.exists();put(dst,f.read_bytes())
print(json.dumps({'test10Pack':sha(body),'candidateApp':app_sha,'catalog':sha(catalog),'index':sha(head),'mediaCount':len(media),'sampleCount':cur}))
