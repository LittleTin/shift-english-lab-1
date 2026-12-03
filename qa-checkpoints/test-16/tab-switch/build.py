"""Build an isolated Test 16 Chrome QA site from immutable Git objects."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile

MAIN = 'c215e062de555ed57ee26454339f58bd9389ba0e'
MEDIA = '31651b659cf544d62f3074f2c33990f522127813'
TOOL = '3cb5f944f54e42a095a72e3efa6bfab4ff62c6d2'
HERE = Path(__file__).resolve().parent
MAIN_PINS = {'assets/app.js':'7b87177094bbabbfa801bf18b684be8e9ff11041',
             'index.html':'d33b2cd2fa7f9641bf6ce1b273cdeedfd11eb2de',
             'question-debug.html':'9c812c1df03c02c2c37885b0608fbaceb2db9620',
             'data/catalog.js':'a107ce83aae35487f22a437fd7950381703aac0e'}
TOOL_PINS = {'tools/add_pack.py':'92ef6274d90594c68b71ffa4ddb94e7e1f1d4173',
             'tools/validate_exam.py':'7539004f24483a985a01bbf95baf308fe7427bef'}
TOOL_PINS.update({'tools/release_qa_v151/continuous_contract.py': '1886413a0083b649c8f8c75b9da2466d80b1b547', 'tools/release_qa_v151/group_layout.py': 'f215ef05ca5112b125c8a9bab8b459d8a7b1a615'})
MAIN_PATHS = ('index.html','question-debug.html','assets/app.js','assets/style.css',
              'assets/favicon.svg','assets/question-uuid.js','assets/shift-sync-config.js',
              'assets/shift-sync-records.js','data')
CHARTS = """// Reviewed Test 16 group chart dimensions.
const T16_REVIEWED_CHARTS=new Map([
 ['t16-g065',[3,'assets/scenes/test-16/q065-graphic.jpg',1200]],
 ['t16-g068',[3,'assets/scenes/test-16/q068-graphic.jpg',1200]],
 ['t16-g095',[4,'assets/scenes/test-16/q095-graphic.jpg',1200]],
]);
function t16ReviewedChart(g){
 const review=T16_REVIEWED_CHARTS.get(g?.id);
 return !!review&&g.testId==='test-16'&&g.part===review[0]&&g.image===review[1]&&g.chartWidthPx===review[2]&&
  !!officialEntry(g.testId)&&typeof g.imageAlt==='string'&&!!g.imageAlt.trim();
}
"""
ANCHOR = "function officialReviewedChart(g){\n return t11ScopedChart(g)"
PREFIX = "function officialReviewedChart(g){\n return t16ReviewedChart(g)||t11ScopedChart(g)"

def run(*args, **kwargs):
    return subprocess.run([str(x) for x in args], check=True, **kwargs)

def extract(repo, ref, paths, out):
    out.mkdir(parents=True,exist_ok=True)
    out=out.resolve(strict=True)
    with tempfile.TemporaryFile() as archive:
        run('git','-C',repo,'archive','--format=tar',ref,'--',*paths,stdout=archive)
        archive.seek(0)
        with tarfile.open(fileobj=archive,mode='r:') as tf:
            members=tf.getmembers()
            for m in members:
                p=(out/m.name).resolve()
                if not p.is_relative_to(out) or not (m.isfile() or m.isdir()):
                    raise SystemExit('Unexpected Git archive entry: '+m.name)
            tf.extractall(out, members=members, filter='data')

def sha(b):
    return hashlib.sha256(b).hexdigest()

def pin(path, wanted):
    b=path.read_bytes()
    actual=hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
    if actual != wanted:
        raise SystemExit(f'Incorrect Git object for {path.name}: {actual}')
    return b

def build(snapshot, output):
    if not shutil.which('ffprobe'):
        raise SystemExit('ffprobe (FFmpeg) must be on PATH before building.')
    main, intake=(snapshot/d for d in ('main','intake'))
    original={p:pin(main/p,w) for p,w in MAIN_PINS.items()}
    for p,w in TOOL_PINS.items():pin(intake/p,w)
    run(sys.executable,HERE/'project.py','--intake',intake,'--base-site',main,'--site',output,
        '--title','Keeping Services on Track','--subtitle','Maintenance handovers · Public access · Service recovery')
    app_path=output/'assets/app.js'
    src=original['assets/app.js'].decode('utf-8')
    if src.count(ANCHOR)!=1 or 'const FORMAL_END_SLACK=2, FORMAL_END_IDLE=1500;' not in src:
        raise SystemExit('Unrecognized chart hook or missing base formal-end correction')
    if 'LISTENING_NOTICE_MS=5050, READING_NOTICE_MS=5050, NOTICE_MIN=5000' not in src or 'noticeVisibleMs(pending)<LISTENING_NOTICE_MS' not in src:
        raise SystemExit('Base is missing the foreground notice minimum')
    if f"assets/app.js?v={sha(original['assets/app.js'])[:16]}" not in original['index.html'].decode('utf-8'):
        raise SystemExit('Base index does not authenticate the pinned app.js via its cache key')
    candidate=src.replace(ANCHOR,CHARTS+PREFIX)
    if candidate.replace(CHARTS+PREFIX,ANCHOR)!=src:
        raise SystemExit('Unexpected app.js scope')
    app_path.write_bytes(candidate.encode('utf-8'))
    versions={p:sha((output/p).read_bytes())[:16] for p in ('assets/app.js','data/catalog.js')}
    for name in ('index.html','question-debug.html'):
        page=(output/name).read_text(encoding='utf-8')
        for p,v in versions.items():
            page=re.sub(r'('+re.escape(p)+r'\?v=)[^"]+',lambda m:m[1]+v,page)
        (output/name).write_text(page,encoding='utf-8', newline='\n')
    qa=output/'_runtime-qa';qa.mkdir()
    for name in ('witness.html','witness.js','witness-read.js','last-group-fixture.js'):
        (qa/name).write_bytes((HERE/name).read_bytes())
    page=(output/'index.html').read_text(encoding='utf-8')
    page=page.replace('<audio id=','<div><a href="_runtime-qa/witness.html" target="_blank" rel="noopener">Open native witness in a new tab</a></div>\n<audio id=',1)
    page=page.replace('<script src="assets/app.js','<script src="_runtime-qa/witness.js"></script>\n<script src="assets/app.js',1)
    (output/'visibility-qa.html').write_text(page,encoding='utf-8', newline='\n')
    last=page.replace('<audio id=', '<div style="position:fixed;top:8px;right:8px;z-index:10000"><button id="qa-start-last" type="button">Prepare final listening group (QA only)</button><p id="qa-last-status"></p></div>\n<audio id=',1)
    # The shipped runtime is closed over an IIFE. Inject only the launcher in a
    # separate QA copy so it uses the production startSession implementation.
    hook=(HERE/'last-group-fixture.js').read_text(encoding='utf-8')
    footer='})();\n'
    if not candidate.endswith(footer):raise SystemExit('Unrecognized QA runtime wrapper')
    qa_runtime=candidate[:-len(footer)]+hook+'\n'+footer
    if qa_runtime.replace(hook+'\n','',1)!=candidate:raise SystemExit('Unintended QA runtime changes')
    (output/'assets/app-final-qa.js').write_bytes(qa_runtime.encode('utf-8'))
    j=sha(qa_runtime.encode('utf-8'))
    last=re.sub(r'assets/app\.js\?v=[^"]+',f'assets/app-final-qa.js?v={j[:16]}',last,count=1)
    (output/'last-listening-qa.html').write_text(last,encoding='utf-8', newline='\n')
    (qa/'last-group-evidence.json').write_text(json.dumps({'productionAppSha256':sha(candidate.encode('utf-8')),'qaAppSha256':j,'fixtureSha256':sha(hook.encode('utf-8'))},indent=2)+'\n',encoding='utf-8',newline='\n')
    run(sys.executable,intake/'tools/validate_exam.py','--site',output,'--authoring',intake/'authoring','test-16.json')
    data={p:sha((output/p).read_bytes()) for p in ('index.html','question-debug.html','assets/app.js','data/catalog.js','data/test-16.js','data/test-16.json')}
    (output/'_runtime-qa/build-evidence.json').write_text(json.dumps({'baseMain':MAIN,'sourceTools':TOOL,'media':MEDIA,'sha256':data},indent=2)+'\n',encoding='utf-8', newline='\n')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo',type=Path,default=Path.cwd())
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--prepared',type=Path,help='validation-only path with pre-materialized main and intake snapshots')
    a=p.parse_args()
    out=a.out.resolve()
    if out.exists():raise SystemExit('Pick a new output directory; an existing directory is not overwritten.')
    if a.prepared:
        build(a.prepared.resolve(),out)
    else:
        with tempfile.TemporaryDirectory(prefix='shift-t16-') as temp:
            snapshot=Path(temp).resolve()
            extract(a.repo.resolve(),MAIN,MAIN_PATHS,snapshot/'main')
            extract(a.repo.resolve(),MEDIA,['authoring/test-16'],snapshot/'intake')
            extract(a.repo.resolve(),TOOL,list(TOOL_PINS),snapshot/'intake')
            build(snapshot,out)
    for baseline, evidence in (
        ('smoke-build-c215e062.json','_runtime-qa/build-evidence.json'),
        ('last-group-build-c215e062.json','_runtime-qa/last-group-evidence.json'),
    ):
        if json.loads((HERE/baseline).read_text(encoding='utf-8')) != json.loads((out/evidence).read_text(encoding='utf-8')):
            raise SystemExit('Candidate baseline mismatch: '+baseline)
    print('Private site ready:',out)

if __name__=='__main__':main()
