from pathlib import Path
import json,hashlib as h,uuid
R=Path(__file__).resolve().parents[1];B=R/'base';S=R/'site';I=R/'intake';A=I/'authoring/test-15';J=lambda f:json.loads(f.read_bytes());L=J(A/'question-lock.json');p=J(S/'data/test-15.json')
ns=uuid.UUID('fa3963cb-8585-4191-a84e-08f061ecd026');H=lambda b:h.sha256(b).hexdigest()
q={z['id']:z for z in p['questions']};g={z['id']:z for z in p['groups']}
sourceJSON=lambda x:J(I/x['path'])
assert len(q)==200 and len(g)==73 and len({uuid.uuid5(ns,k) for k in q})==200
assert all(str(uuid.uuid5(ns,r['questionId']))==r['uuidv5'] for r in L['questions'])
oldids={x['id'] for i in range(1,15) for x in J(B/f'data/test-{i:02}.json')['questions']}
assert not(set(q)&oldids) and len(oldids)==2800
sets=set();old={str(f.relative_to(B)):f for f in B.rglob('*') if f.is_file()}
new={str(f.relative_to(S)):f for f in S.rglob('*') if f.is_file()}
assert old.keys()<=new.keys()
changed=[]
for name,val in new.items():
 if name in old and val.stat().st_ino==old[name].stat().st_ino:continue
 x=val.read_bytes()
 if name not in old or x!=old[name].read_bytes():
  if name in old:sets.add(name)
  changed.append(dict(path=name,sha256=H(x),gitBlob=h.sha1(f'blob {len(x)}\0'.encode()+x).hexdigest(),bytes=len(x)))
assert len(changed)==123 and sets=={'assets/app.js','index.html','data/catalog.js','question-debug.html'},sets
topic=[];locale=[];titles=[];charts=[]
for r in L['questions']:
 orig=sourceJSON(r);row=q[orig['id']];allowed={'tags','topic','graphicRequired'}
 assert {k:v for k,v in orig.items() if k not in allowed}=={k:v for k,v in row.items() if k not in allowed},orig['id']
 if orig.get('graphicRequired')!=row.get('graphicRequired'):
  assert row['graphicRequired']==True;charts.append(row['number'])
 if orig['topic']!=row['topic']:
  assert orig['topic'] in row['tags'];topic.append([orig['id'],orig['topic'],row['topic']])
assert sorted(charts)==[38,80]
for r in L['groups']:
 orig=sourceJSON(r);gid=orig['id'];row=g[gid]
 fields={'topic','tags','title','titleZh','audio','audioStart','audioEnd','duration','image','imageAlt','imageAltZh','chartWidthPx','graphicLocal','audioSpeakers'}
 assert {k:v for k,v in orig.items() if k not in fields}=={k:v for k,v in row.items() if k not in fields},gid
 if orig.get('title')!=row.get('title'):assert orig['part']==2 and not orig.get('title');titles.append(gid)
 if orig.get('audioSpeakers')!=row.get('audioSpeakers'):locale.append(gid)
assert len(titles)==25 and sorted(locale)==['t15-g023','t15-g086','t15-g092']
assert not(set(qr['topic'] for qr in p['questions'])-{'business','daily','manufacturing','technology'})
qa=R/'qa';rt=J(qa/'runtime-reference.log');assert rt['failures']=={}
out=dict(projectionOnly=True,status='pass: derived runtime metadata; questions/choices/explanations/UUID/media byte sources preserved',lock='t15-q-lock-v1',newQuestionCount=len(q),existingQuestionCount=len(oldids),oldTreeFilesUnchanged=len(old)-len(sets),siteTotalBytes=sum(v.stat().st_size for v in new.values()),additiveDiff=changed,topicMap=topic,newNeutralGroupTitles=titles,manuscriptLocales=locale,mediaReferenceOldAndNew=rt)
(qa/'runtime-exact-preflight.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('scope',len(changed),'protected',len(old)-len(sets),'bytes',out['siteTotalBytes'],'topic labels',len(topic))
