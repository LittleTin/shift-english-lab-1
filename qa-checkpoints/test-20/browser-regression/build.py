"""Rebuild the isolated Test 20 browser candidate from pinned local Git objects."""
import argparse,hashlib,json,re,shutil,subprocess,sys,tarfile,tempfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
MAIN='538687059ffab8a3c6357a683730ef26cc83c441'
INTAKE='2c754fa211605b0c2b8c58a39e3ad08fd73e3b9d'
TOOLS='2c754fa211605b0c2b8c58a39e3ad08fd73e3b9d'
MAIN_PATHS=('index.html','question-debug.html','assets/app.js','assets/style.css','assets/favicon.svg',
 'assets/question-uuid.js','assets/shift-sync-config.js','assets/shift-sync-records.js','data')
TOOL_PINS={'tools/add_pack.py':'92ef6274d90594c68b71ffa4ddb94e7e1f1d4173',
 'tools/validate_exam.py':'7539004f24483a985a01bbf95baf308fe7427bef',
 'tools/release_qa_v151/continuous_contract.py':'9207f836daf8183ae2b76818b6b245b88591b47a',
 'tools/release_qa_v151/group_layout.py':'f215ef05ca5112b125c8a9bab8b459d8a7b1a615'}
MAIN_PINS={"assets/app.js": "2b41fcf0404cb902df1b4052120629120bbfd699", "data/catalog.js": "33adc7c9b0513cb45eec85172577f2b81fbb2d7f", "index.html": "adf9baeed7d7aa49518916f73070ef2cdf6f59ac", "question-debug.html": "d2921bdea92a9adedd95b5c3d329c273da4e6c30"}
CORE=('assets/app.js','data/catalog.js','data/test-20.js','data/test-20.json','index.html','question-debug.html')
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
CHART="""// Reviewed Test 20 chart dimensions for the isolated QA candidate.
const T20_REVIEWED_CHARTS=new Map([
 ['t20-g041',[3,'assets/scenes/test-20/q041-graphic.jpg',840]],
 ['t20-g065',[3,'assets/scenes/test-20/q065-graphic.jpg',840]],
 ['t20-g083',[4,'assets/scenes/test-20/q083-graphic.jpg',840]],
 ['t20-g089',[4,'assets/scenes/test-20/q089-graphic.jpg',840]],
 ['t20-g098',[4,'assets/scenes/test-20/q098-graphic.jpg',840]],
]);
function t20ReviewedChart(g){
 const review=T20_REVIEWED_CHARTS.get(g?.id);
 return !!review&&g.testId==='test-20'&&g.part===review[0]&&g.image===review[1]&&g.chartWidthPx===review[2]&&
  !!officialEntry(g.testId)&&typeof g.imageAlt==='string'&&!!g.imageAlt.trim();
}
"""
def build(main,intake,out):
 if not shutil.which('ffprobe'):raise SystemExit('Install ffprobe before building.')
 pins(main,MAIN_PINS);pins(intake,TOOL_PINS)
 run(sys.executable,HERE/'project.py','--intake',intake,'--base-site',main,'--site',out,'--title','The Choices Behind the Words','--subtitle','Community events · Service decisions · Everyday plans')
 app=out/'assets/app.js';src=app.read_bytes().decode()
 anchor='function officialReviewedChart(g){\n return '
 after=CHART+'function officialReviewedChart(g){\n return t20ReviewedChart(g)||'
 if src.count(anchor)!=1 or sha(src.encode())!='5bf40ea5688106b5b30c0ea39257131aa741f0080bd037e14c314b5ccd89a397':raise SystemExit('Unexpected baseline')
 candidate=src.replace(anchor,after);assert candidate.replace(after,anchor)==src
 app.write_bytes(candidate.encode())
 def v(name):return sha((out/name).read_bytes())
 for p in ('index.html','question-debug.html'):
  f=out/p;s=f.read_text(encoding='utf-8')
  for dest in ('assets/app.js','data/catalog.js'):s=re.sub(r'('+re.escape(dest)+r'\?v=)[^"]+',lambda m,dest=dest:m[1]+v(dest)[:16],s)
  f.write_text(s,encoding='utf-8',newline='\n')
 run(sys.executable,intake/'tools/validate_exam.py','--site',out,'--authoring',intake/'authoring','test-20.json')
 ev={k:v(k) for k in CORE};expected=json.loads((HERE/'expected-core.json').read_bytes())
 if ev!=expected:raise SystemExit('Candidate does not match previously validated core.')
 qa=out/'_qa';qa.mkdir()
 (qa/'build-evidence.json').write_text(json.dumps(dict(main=MAIN,intake=INTAKE,tools=TOOLS,sha256=ev),indent=2)+'\n',encoding='utf-8',newline='\n')
 (qa/'mobile-320.html').write_text('<!doctype html><meta charset="utf-8"><title>Test 20 320px check</title><iframe title="Test 20 mobile-width candidate" src="../index.html" width="320" height="600" style="display:block;border:0"></iframe>\n',encoding='utf-8',newline='\n')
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
 name='assets/app-t20-last-qa.js'
 (out/name).write_bytes(fixture.encode())
 last=page.replace('<audio id=', '<div style="position:fixed;top:8px;right:8px;z-index:10000"><button id="qa-start-last" type="button">Prepare final listening group (QA only)</button><p id="qa-last-status"></p></div>\n<audio id=',1)
 last=re.sub(r'assets/app\.js\?v=[^"]+',f'{name}?v={v(name)[:16]}',last,count=1)
 (out/'last-listening-qa.html').write_text(last,encoding='utf-8',newline='\n')
 last_ev=dict(productionAppSha256=ev['assets/app.js'],qaAppSha256=v(name),fixtureSha256=sha(hook.encode()))
 if last_ev!=json.loads((HERE/'expected-last-group.json').read_bytes()):raise SystemExit('Last-group fixture does not match pinned hashes.')
 (qa/'last-group-build-evidence.json').write_text(json.dumps(last_ev,indent=2)+'\n',encoding='utf-8',newline='\n')
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,default=Path.cwd());p.add_argument('--out',type=Path,required=True);p.add_argument('--prepared-main',type=Path);p.add_argument('--prepared-intake',type=Path);a=p.parse_args()
 out=a.out.resolve()
 if out.exists():raise SystemExit('Use a new output path.')
 if a.prepared_main and a.prepared_intake:build(a.prepared_main.resolve(),a.prepared_intake.resolve(),out)
 elif a.prepared_main or a.prepared_intake:raise SystemExit('Both prepared inputs are required.')
 else:
  with tempfile.TemporaryDirectory(prefix='shift-t20-native-') as td:
   p=Path(td).resolve(strict=True);extract(a.repo,MAIN,MAIN_PATHS,p/'main');extract(a.repo,INTAKE,['authoring/test-20'],p/'intake');extract(a.repo,TOOLS,list(TOOL_PINS),p/'intake');build(p/'main',p/'intake',out)
if __name__=='__main__':main()
