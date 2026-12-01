"Build Test 10's normalized release-lock input without changing the frozen source or candidate site."
import argparse,json,pathlib,shutil,sys
cli=argparse.ArgumentParser()
cli.add_argument('--validator-tools',type=pathlib.Path,required=True)
cli.add_argument('--site',type=pathlib.Path,required=True)
cli.add_argument('--out',type=pathlib.Path,required=True)
a=cli.parse_args()
sys.path.insert(0,str(a.validator_tools.resolve()))
from exam_lock import media_refs,geometry,continuous_role,continuous_owner,frames48
site,source=a.site.resolve(),a.out.resolve()
assert site.is_dir() and not source.exists() and not source.is_relative_to(site)
tid='test-10'
assert (site/'assets/scenes/formal-example.svg').is_file()
p=json.loads((site/'data/test-10.json').read_bytes()); plan=p['listeningPlan']; qs=p['questions']; gs=p['groups']; by={g['id']:g for g in gs}
geo=geometry(plan,tid)
def save(path,val):
 x=source/path;x.parent.mkdir(parents=True,exist_ok=True)
 x.write_text(json.dumps(val,ensure_ascii=False,separators=(',',':'))+'\n')
smap={}
def keep(url,owner):
 if url not in smap:
  smap[url]=owner+'/media/'+url
  dst=source/smap[url];dst.parent.mkdir(parents=True,exist_ok=True)
  shutil.copy2(site/url,dst)
 return smap[url]
def deps(roles):
 return [dict(url=u,source=smap[u]) for u in sorted({r['url'] for r in roles})]
for gid,r in geo.items():
 u=r['src'];assert keep(u,f'{tid}/groups/{gid}')==continuous_owner(tid,gid,u)
gp=[]
for g in gs:
 gid=g['id']; owner=f'{tid}/groups/{gid}'
 urls=set(media_refs(g))
 if gid in geo:urls.add(geo[gid]['src'])
 for u in urls:keep(u,owner)
 if urls:save(owner+'/media.json',dict(files=[dict(url=u,source=smap[u]) for u in sorted(urls)]))
 path=owner+'/group.json'; gp.append(path);save(path,g)
qp=[]
for q in qs:
 gid=q.get('groupId');g=by.get(gid);qid=q['id'];owner=f"{tid}/questions/Q{q['number']:03}"
 roles=[]
 for u in sorted(set(media_refs(q))):
  keep(u,owner);roles.append(dict(url=u,role='question-asset',question=qid))
 if g:
  if gid in geo:roles.append(continuous_role(geo[gid],gid))
  for u in sorted(set(media_refs(g))):
   if u==g.get('audio'):
    a,b=g['audioStart'],g['audioEnd']
    roles.append(dict(url=u,role='practice-audio',group=gid,start=a,end=b,startSample48k=frames48(a),endSample48k=frames48(b)))
   else:roles.append(dict(url=u,role='group-visual',group=gid))
  for i,f in enumerate(plan['frames']):
   if f.get('src') and f['groupId']==gid and f.get('questionId') in (None,qid):
    a,b=f['start'],f['end']
    roles.append(dict(url=f['src'],role=f['role'],group=gid,question=f.get('questionId'),frame=i,timelineAt=f['at'],start=a,end=b,startSample48k=frames48(a),endSample48k=frames48(b)))
 for role in roles:role['source']=smap[role['url']]
 save(owner+'/media.json',dict(files=deps(roles),question=qid,groupSource=f'{tid}/groups/{gid}/group.json' if gid else None,roles=roles))
 path=owner+'/question.json';qp.append(path);save(path,q)
remaining=sorted(set(media_refs(p))-set(smap))
for u in remaining:keep(u,tid+'/common')
save(tid+'/common/media.json',{'files':[dict(url=u,source=smap[u]) for u in remaining]})
save(tid+'/exam.json',dict(testId=tid,metadata={k:v for k,v in p.items() if k not in {'questions','groups'}},records=dict(questions=qp,groups=gp)))
print(len(qp),len(gp),len(smap),remaining)
