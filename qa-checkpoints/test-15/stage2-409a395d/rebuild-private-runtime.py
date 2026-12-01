from pathlib import Path
import shutil,os,hashlib as h,json,re
import struct
R=Path(__file__).resolve().parents[1];I=R/'intake';S=R/'site';B=R/'base';A=I/'authoring/test-15';T='test-15'
J=lambda f:json.loads(f.read_bytes());H=lambda b:h.sha256(b).hexdigest()
dump=lambda v:json.dumps(v,separators=(',',':'),ensure_ascii=False)
def write(p,b):
 p.parent.mkdir(parents=True,exist_ok=True);p.unlink(missing_ok=True);p.write_bytes(b if isinstance(b,bytes) else b.encode())
if not (S/'index.html').is_file():shutil.copytree(B,S,copy_function=os.link,dirs_exist_ok=True)
L=J(A/'question-lock.json')
assert H((A/'question-lock.json').read_bytes())=='1e82a382ccbbeed34ca80e838729454e2bf759637b25402d2aadde73095d7814'
def source(x):
 p=I/x['path'];assert H(p.read_bytes())==x['sha256'];return J(p)
Q=[source(x) for x in L['questions']];Q.sort(key=lambda x:x['number']);G=[source(x) for x in L['groups']];GG={g['id']:g for g in G};qq={q['number']:q for q in Q}
for q in Q:q.setdefault('tags',[])
rs=J(A/'recording/media-intake.json');routes={g['id']:g for g in rs['groups']}
mg={g['id']:g for m in L['recordingManuscripts'] for g in source(m)['groups']}
def add(src,dest,sha):
 raw=(I/src).read_bytes();assert H(raw)==sha
 x=S/dest;x.parent.mkdir(parents=True,exist_ok=True)
 if not x.exists():os.link(I/src,x)
 assert H(x.read_bytes())==sha
def jpg_width(p):
 a=p.read_bytes();i=2
 while i<len(a)-10:
  assert a[i]==255
  j=a[i+1];s=int.from_bytes(a[i+2:i+4],'big')
  if j in (192,193,194,195):return int.from_bytes(a[i+7:i+9],'big')
  i+=2+s
 raise ValueError(p)
charts=[]
for x in L['visualAssets']:
 p=x['path']
 if 'unscored-example' in p:dst='assets/scenes/test-15/formal-example.jpg'
 elif '/questions/' in p:
  n=int(re.search('/Q(\\d+)/',p)[1]);q=qq[n];g=GG[q['groupId']];dst=f'assets/scenes/{T}/q{n:03}.jpg'
  g.update(image=dst,imageAlt=f'Photograph for listening question {n}.',imageAltZh=f'聽力第 {n} 題的照片。')
 else:
  gid=p.split('/')[3];n=int(gid[-3:]); q=qq[n];g=GG[gid];dst=f'assets/scenes/{T}/q{n:03}-graphic.jpg';b=g['graphicBrief'];w=jpg_width(I/p)
  q['graphicRequired']=True;g.update(image=dst,imageAlt=b['title'],chartWidthPx=w,graphicLocal=dict(equivalentEn=b['alt'],equivalentZh=b['altZh']));charts.append((gid,g['part'],q['id'],dst,w))
 add(p,dst,x['sha256'])
zero={'response','edge-lead','edge-tail','cue-gap','unscored-example-wait'}
modes={}
frames=[];total=0;asset={}
for gid,rt in sorted(routes.items(), key=lambda x:x[1]['questionNumbers'][0]):
 g=GG[gid]; ms=mg[gid]; sp={x['speaker']:x['locale'] for x in ms['speech']}
 for x in g['audioSpeakers']:x['locale']=sp[x['speaker']]
 rec=J(I/rt['receiptGitPath'])
 for m in ('formal','practice'):
  e=rec['media'][m];src=f'audio/{m}-groups/{T}/{gid}.ogg';s=e['decodedSamples'];add(e['path'],src,e['sha256'])
  if m=='practice':g.update(audio=src,audioStart=0,audioEnd=s/48000,duration=s/48000);continue
  modes[gid]=dict(src=src,duration=s/48000,totalSamples=s)
  f=src;fs=s
 ex=False
 for u in rec['formalPhases']:
  ph=u['phase'];a,b=u['startFrame48k'],u['endFrame48k']
  if a==b:
   assert (ph,ex) in (('show-unscored-example',False),('hide-unscored-example',True));ex=not ex;continue
  ro={'edge-lead':'intro' if gid=='t15-g001' else 'gap','opening':'intro','part-direction':'direction','question-number':'cue','group-range':'cue','cue-gap':'gap','shared':'passage','question-stem':'question','response':'answer','closing':'closing','edge-tail':'gap'}.get(ph,'example' if ex else None)
  assert ro
  k='silence' if ph in zero else 'audio'
  row=dict(groupId=gid,part=g['part'],at=(total+a)/48000,duration=(b-a)/48000,role=ro,kind=k)
  if k=='audio':row.update(src=f,start=a/48000,end=b/48000)
  if k=='silence' and ex:row.update(role='gap',displayRole='example')
  if gid=='t15-g098' and ph=='edge-tail':row['displayRole']='closing'
  if ph in ('response','question-stem'):row['questionId']=qq[u['question']]['id']
  frames.append(row)
 total+=fs
assert total==191210998 and len(frames)==454
plan=dict(schemaVersion=1,testId=T,audioEdition='toeic-1',sampleRate=48000,totalSamples=total,duration=total/48000,formalExample=dict(image='assets/scenes/test-15/formal-example.jpg',alt='Formal listening example photograph.'),groupAudio=modes,frames=frames)
pack=dict(schemaVersion=1,testId=T,revision=1,title='Test 15',questions=Q,groups=G,listeningPlan=plan)
data=dump(pack)
write(S/'data/test-15.json',data+'\n');write(S/'data/test-15.js','window.SHIFT_PACKS=window.SHIFT_PACKS||[];window.SHIFT_PACKS.push('+data+');\n')
cp=(B/'data/catalog.js').read_text(); start=cp.index('=')+1; cat,end=json.JSONDecoder().raw_decode(cp[start:]);cat['assetRevision']='t15-409a395d';cat['tests'].append(dict(id=T,title='Test 15',subtitle='Independent edition · Listening and Reading',reading=100,listening=100,path=f'data/{T}.js',topics=sorted({q['topic'] for q in Q})))
write(S/'data/catalog.js',cp[:start]+dump(cat)+cp[start+end:])
app=(B/'assets/app.js').read_text()
tmpl=app[app.index('function t14ScopedChart'):app.index('function officialReviewedChart')]
entries='\n'.join(f" ['{gid}',[{part},'{qid}','{dst}',{width}]]," for gid,part,qid,dst,width in charts)
helper='const T15_SCOPED_CHARTS=new Map([\n'+entries+'\n]);\n'+tmpl.replace('T14_SCOPED','T15_SCOPED').replace('t14Scoped','t15Scoped').replace('test-14','test-15')
app=app.replace('function officialReviewedChart(g){',helper+'function officialReviewedChart(g){').replace("['test-11','test-12','test-13','test-14'].includes(q.testId)","['test-11','test-12','test-13','test-14','test-15'].includes(q.testId)")
app=app.replace('||t14ScopedChart(g,q))','||t14ScopedChart(g,q)||t15ScopedChart(g,q))').replace('||t14ScopedChart(g)||g?.testId','||t14ScopedChart(g)||t15ScopedChart(g)||g?.testId').replace('||t14ScopedChart(g))&&','||t14ScopedChart(g)||t15ScopedChart(g))&&').replace('&&!T14_SCOPED_CHARTS.has(g.id)','&&!T14_SCOPED_CHARTS.has(g.id)&&!T15_SCOPED_CHARTS.has(g.id)')
topics=",news:'News & Media',arts:'Arts & Culture',community:'Community',conservation:'Conservation',office:'Office',publishing:'Publishing',retail:'Retail',transport:'Public Transit',transportation:'Transport Operations',workplace:'Workplace',agriculture:'Agriculture','public-services':'Public Services','science-logistics':'Science Logistics'"
app=re.sub(r"^(const TOPICS=\{[^\n]*)(\};)$",lambda m:m[1]+topics+m[2],app,flags=re.M,count=1)
app=app.replace("daily:'Transport · Dining · Travel'}[id]","daily:'Transport · Dining · Travel',news:'News reports · Updates',arts:'Performances · Exhibits',community:'Local activities · Shared spaces',conservation:'Habitats · Field visits',office:'Appointments · Scheduling',publishing:'Editing · Production',retail:'Shopping · Orders',transport:'Routes · Transfers',transportation:'Travel planning · Services',workplace:'Policies · Staff communication',agriculture:'Farming · Supplies','public-services':'Public notices · Services','science-logistics':'Research · Equipment'}[id]")
write(S/'assets/app.js',app)
for page in ('index.html','question-debug.html'):
 r=(B/page).read_text()
 for a in ('data/catalog.js','assets/app.js'):
  r=re.sub(re.escape(a)+r'\?v=[^"\']+',a+'?v='+H((S/a).read_bytes())[:16],r)
 write(S/page,r)
for p in ('assets/app.js','data/test-15.json','data/test-15.js','data/catalog.js','index.html','question-debug.html'):print(p,H((S/p).read_bytes()))
