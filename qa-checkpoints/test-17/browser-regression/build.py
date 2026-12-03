"""Rebuild the isolated Test 17 browser candidate from pinned local Git objects."""
import argparse,hashlib,json,re,shutil,subprocess,sys,tarfile,tempfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
MAIN='c215e062de555ed57ee26454339f58bd9389ba0e'
V2='2bf855d81febb47409562a684928a4f2c3733f8c'
TOOLS='3cb5f944f54e42a095a72e3efa6bfab4ff62c6d2'
MAIN_PATHS=('index.html','question-debug.html','assets/app.js','assets/style.css','assets/favicon.svg',
 'assets/question-uuid.js','assets/shift-sync-config.js','assets/shift-sync-records.js','data')
TOOL_PINS={'tools/add_pack.py':'92ef6274d90594c68b71ffa4ddb94e7e1f1d4173',
 'tools/validate_exam.py':'7539004f24483a985a01bbf95baf308fe7427bef',
 'tools/release_qa_v151/continuous_contract.py':'1886413a0083b649c8f8c75b9da2466d80b1b547',
 'tools/release_qa_v151/group_layout.py':'f215ef05ca5112b125c8a9bab8b459d8a7b1a615'}
MAIN_PINS={'assets/app.js':'7b87177094bbabbfa801bf18b684be8e9ff11041','index.html':'d33b2cd2fa7f9641bf6ce1b273cdeedfd11eb2de',
 'question-debug.html':'9c812c1df03c02c2c37885b0608fbaceb2db9620','data/catalog.js':'a107ce83aae35487f22a437fd7950381703aac0e'}
CORE=('assets/app.js','data/catalog.js','data/test-17.js','data/test-17.json','index.html','question-debug.html')
def run(*args,**kwargs):return subprocess.run(tuple(map(str,args)),check=True,**kwargs)
def sha(b):return hashlib.sha256(b).hexdigest()
def git(b):return hashlib.sha1(f'blob {len(b)}'.encode()+bytes([0])+b).hexdigest()
def pins(root,expected):
 for p,x in expected.items():
  if git((root/p).read_bytes())!=x:raise SystemExit('Blob pin mismatch: '+p)
def extract(repo,ref,paths,out):
 out.mkdir(parents=True,exist_ok=True)
 # Windows TEMP can use a short alias; compare canonical paths on both sides.
 out=out.resolve(strict=True)
 with tempfile.TemporaryFile() as raw:
  run('git','-C',repo,'archive','--format=tar',ref,'--',*paths,stdout=raw)
  raw.seek(0)
  with tarfile.open(fileobj=raw,mode='r:') as a:
   for m in a.getmembers():
    if not (out/m.name).resolve().is_relative_to(out) or not (m.isfile() or m.isdir()):raise SystemExit('Unsafe archive entry')
   a.extractall(out,filter='data')
CHART="""// Reviewed Test 17 group chart dimensions for the isolated QA candidate.
const T17_REVIEWED_CHARTS=new Map([
 ['t17-g068',[3,'assets/scenes/test-17/q068-graphic.jpg',1200]],
 ['t17-g089',[4,'assets/scenes/test-17/q089-graphic.jpg',1200]],
 ['t17-g095',[4,'assets/scenes/test-17/q095-graphic.jpg',1200]],
]);
function t17ReviewedChart(g){
 const review=T17_REVIEWED_CHARTS.get(g?.id);
 return !!review&&g.testId==='test-17'&&g.part===review[0]&&g.image===review[1]&&g.chartWidthPx===review[2]&&
  !!officialEntry(g.testId)&&typeof g.imageAlt==='string'&&!!g.imageAlt.trim();
}
"""
def build(main,intake,out):
 if not shutil.which('ffprobe'):raise SystemExit('Install ffprobe before building.')
 pins(main,MAIN_PINS);pins(intake,TOOL_PINS)
 run(sys.executable,HERE/'project.py','--intake',intake,'--base-site',main,'--site',out,'--title','Clear Signals, Better Choices','--subtitle','Household decisions · Community activities · Customer commitments')
 app=out/'assets/app.js';src=app.read_bytes().decode()
 anchor='function officialReviewedChart(g){\n return t11ScopedChart(g)'
 after=CHART+'function officialReviewedChart(g){\n return t17ReviewedChart(g)||t11ScopedChart(g)'
 if src.count(anchor)!=1 or sha(src.encode())!='4832e0c129c2f712ddc55e96de29441043a19f9841b24701e866f3b0177bf66b':raise SystemExit('Unexpected baseline')
 candidate=src.replace(anchor,after);assert candidate.replace(after,anchor)==src
 app.write_bytes(candidate.encode())
 def v(name):return sha((out/name).read_bytes())
 for p in ('index.html','question-debug.html'):
  f=out/p;s=f.read_text(encoding='utf-8')
  for dest in ('assets/app.js','data/catalog.js'):s=re.sub(r'('+re.escape(dest)+r'\?v=)[^"]+',lambda m,dest=dest:m[1]+v(dest)[:16],s)
  f.write_text(s,encoding='utf-8',newline='\n')
 run(sys.executable,intake/'tools/validate_exam.py','--site',out,'--authoring',intake/'authoring','test-17.json')
 ev={k:v(k) for k in CORE};expected=json.loads((HERE/'expected-core-c215e062.json').read_bytes())
 if ev!=expected:raise SystemExit('Candidate does not match previously validated core.')
 qa=out/'_qa';qa.mkdir()
 (qa/'build-evidence.json').write_text(json.dumps(dict(main=MAIN,v2=V2,tools=TOOLS,sha256=ev),indent=2)+'\n',encoding='utf-8',newline='\n')
 (qa/'mobile-320.html').write_text('<!doctype html><meta charset="utf-8"><title>Test 17 320px check</title><iframe title="Test 17 mobile-width candidate" src="../index.html" width="320" height="600" style="display:block;border:0"></iframe>\n',encoding='utf-8',newline='\n')
 for name in ('witness.html','witness.js','witness-read.js','last-group-fixture.js'):
  (qa/name).write_bytes((HERE/name).read_bytes())
 page=(out/'index.html').read_text(encoding='utf-8')
 assert page.count('<audio id=')==1 and page.count('<script src="assets/app.js')==1
 page=page.replace('<audio id=','<div><a href="_qa/witness.html" target="_blank" rel="noopener">Open native witness in a new tab</a></div>\n<audio id=',1)
 page=page.replace('<script src="assets/app.js','<script src="_qa/witness.js"></script>\n<script src="assets/app.js',1)
 (out/'visibility-qa.html').write_text(page,encoding='utf-8',newline='\n')
 footer='})();\n';assert candidate.endswith(footer)
 hook=(HERE/'last-group-fixture.js').read_text(encoding='utf-8')
 fixture=candidate[:-len(footer)]+hook+'\n'+footer
 assert fixture.replace(hook+'\n','',1)==candidate
 name='assets/app-t17-last-qa.js'
 (out/name).write_bytes(fixture.encode())
 last=page.replace('<audio id=', '<div style="position:fixed;top:8px;right:8px;z-index:10000"><button id="qa-start-last" type="button">Prepare final listening group (QA only)</button><p id="qa-last-status"></p></div>\n<audio id=',1)
 last=re.sub(r'assets/app\.js\?v=[^"]+',f'{name}?v={v(name)[:16]}',last,count=1)
 (out/'last-listening-qa.html').write_text(last,encoding='utf-8',newline='\n')
 last_ev=dict(productionAppSha256=ev['assets/app.js'],qaAppSha256=v(name),fixtureSha256=sha(hook.encode()))
 if last_ev!=json.loads((HERE/'expected-last-group-c215e062.json').read_bytes()):raise SystemExit('Last-group fixture does not match pinned hashes.')
 (qa/'last-group-build-evidence.json').write_text(json.dumps(last_ev,indent=2)+'\n',encoding='utf-8',newline='\n')
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,default=Path.cwd());p.add_argument('--out',type=Path,required=True);p.add_argument('--prepared-main',type=Path);p.add_argument('--prepared-intake',type=Path);a=p.parse_args()
 out=a.out.resolve()
 if out.exists():raise SystemExit('Use a new output path.')
 if a.prepared_main and a.prepared_intake:build(a.prepared_main.resolve(),a.prepared_intake.resolve(),out)
 elif a.prepared_main or a.prepared_intake:raise SystemExit('Both prepared inputs are required.')
 else:
  with tempfile.TemporaryDirectory(prefix='shift-t17-native-') as td:
   p=Path(td).resolve(strict=True);extract(a.repo,MAIN,MAIN_PATHS,p/'main');extract(a.repo,V2,['authoring/test-17'],p/'intake');extract(a.repo,TOOLS,list(TOOL_PINS),p/'intake');build(p/'main',p/'intake',out)
if __name__=='__main__':main()
