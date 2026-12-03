"""Offline projection of byte-exact T17 owner intake to a private web root."""
import argparse,hashlib,json,shutil,sys
from pathlib import Path
P='authoring/test-17/'
LOCK='15b9110c7ce80035e6cad2227108cf6da36a5438'
LOCKCOMMIT='dc0a32a2e050b89b1a9daac6b268f4ebbaf85d52'
DELIVERY='c2a6e3070f4a454968888cb5aaee15810347193d'
RATE=48000
h=lambda b:hashlib.sha256(b).hexdigest()
git=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def store(path,b):
 path.parent.mkdir(parents=True,exist_ok=True)
 with path.open('xb') as f:f.write(b)
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--intake',type=Path,required=True)
 ap.add_argument('--base-site',type=Path,required=True,help='read-only previously published repo snapshot')
 ap.add_argument('--site',type=Path,required=True,help='new private destination, must not exist')
 ap.add_argument('--title',required=True);ap.add_argument('--subtitle',required=True)
 a=ap.parse_args(); root=a.intake.resolve(); base=a.base_site.resolve(); site=a.site.resolve()
 assert not site.exists() and not site.is_relative_to(base) and not site.is_relative_to(root)
 assert (base/'index.html').is_file() and (base/'data/catalog.js').is_file()
 assert not (base/'data/test-17.json').exists()
 def read(path,pin=None):
  assert path.startswith(P) and '..' not in Path(path).parts
  f=root/path
  assert f.resolve().is_relative_to(root)
  b=f.read_bytes()
  if pin:
   assert len(b)==pin['bytes'] and h(b)==pin['sha256'] and git(b)==pin['gitBlob'],path
  return b
 lb=read(P+'question-lock.json'); assert git(lb)==LOCK
 lock=json.loads(lb); assert lock['lockVersion']=='t17-q-lock-v2'
 prev=lock['supersedes']; assert prev['lockVersion']=='t17-q-lock-v1' and prev['commit']==LOCKCOMMIT
 prior=json.loads(read(prev['archive']['path'],prev['archive']))
 assert lock['ownerAudioDelivery']['originalRecordingLock']=={'version':prior['lockVersion'],'commit':LOCKCOMMIT}
 for k in ('questions','recordingManuscripts','visualAssets','controls'):
  assert lock[k]==prior[k],k
 assert [g for g in lock['groups'] if g['part']<5]==[g for g in prior['groups'] if g['part']<5]
 assert lock['ownerAudioDelivery']['repositoryPathIndex']==prior['ownerAudioDelivery']['repositoryPathIndex']

 qs=[json.loads(read(x['path'],x)) for x in lock['questions']]
 gs=[json.loads(read(x['path'],x)) for x in lock['groups']]
 for x in qs:x.setdefault('tags',[])
 for x in gs:
  if x['part']==2:
   n=int(x['id'].split('-g')[-1])
   x.setdefault('title',f'Question–Response {n}')
   x.setdefault('titleZh',f'問答第 {n} 題')
 visual={x['path']:x for x in lock['visualAssets']}; assert len(visual)==10
 routepin=lock['ownerAudioDelivery']['repositoryPathIndex']
 routes={x['id']:x for x in json.loads(read(routepin['path'],routepin))['groups']}
 mss={x['path']:x for x in lock['recordingManuscripts']}
 lockedjobs={}
 for path,pin in mss.items():
  for g in json.loads(read(path,pin))['groups']:lockedjobs[g['id']]=g
 q={x['number']:x for x in qs}; g={x['id']:x for x in gs}
 assert set(q)==set(range(1,201)) and len(gs)==len(g)==73 and len(routes)==len(lockedjobs)==54
 files={}; assets={}; frames=[]; groupaudio={}; absolute=0; response=[]
 seo='assets/scenes/test-17/'
 def visual_link(src,dst):
  assert src not in assets
  assets[src]=dst;files[dst]=read(src,visual[src])
 def getv(part):
  return visual[part]['sha256']
 example=P+'common/unscored-example/photo.jpg'
 visual_link(example,seo+'formal-example.jpg')
 phase_roles={'opening':'intro','part-direction':'direction','unscored-example-statement':'example','unscored-example-feedback':'example',
 'question-number':'cue','group-range':'cue','shared':'passage','question-stem':'question','response':'answer','closing':'closing',
 'edge-lead':'gap','edge-tail':'gap','cue-gap':'gap','unscored-example-wait':'gap'}
 silence={'edge-lead','edge-tail','cue-gap','response','unscored-example-wait'}
 order=list(dict.fromkeys(q[n]['groupId'] for n in range(1,101)))
 brief={}
 for gid in order:
  route=routes[gid]; item=g[gid]; m=lockedjobs[gid]
  rb=read(route['receiptGitPath']); receipt=json.loads(rb)
  assert receipt['questionLockCommit']==LOCKCOMMIT
  assert receipt['testId']=='test-17' and receipt['groupId']==gid
  assert receipt['lockVersion']=='t17-q-lock-v1'
  assert route['questionNumbers']==receipt['questionNumbers']==[x['number'] for x in m['questions']]
  path=route['manuscriptPath']; assert receipt['manuscript']=={'file':path,'sha256':mss[path]['sha256']}
  assert receipt['lockedGroupSource']==m['source']['path']
  part=item['part']; assert part==route['part']==m['part']
  if part==1:
   n=route['questionNumbers'][0]
   src=P+f'questions/Q{n:03}/media/photo.jpg'; dst=seo+f'q{n:03}.jpg'
   assert q[n]['imageSha256']==getv(src)
   visual_link(src,dst);item.update(image=dst,imageAlt=f'Photograph for listening question {n}.',imageAltZh=f'聽力第 {n} 題的照片。')
  chart=P+f'groups/{gid}/media/graphic.jpg'
  if chart in visual:
   n=route['questionNumbers'][0]; dst=seo+f'q{n:03}-graphic.jpg'
   assert item['graphicSha256']==getv(chart)
   assert gid in {'t17-g068','t17-g089','t17-g095'}
   visual_link(chart,dst);item.update(image=dst,chartWidthPx=1200,imageAlt=item['graphicBrief']['alt'],imageAltZh=item['graphicBrief']['altZh'])
  brief[gid]={'receiptSha256':h(rb)}
  for mode in ('practice','formal'):
   src=route[mode+'GitPath']; rec=receipt['media'][mode]
   url=f'audio/{mode}-groups/test-17/{gid}.ogg'
   assert src.endswith('/'+url) and rec['path']==src
   b=read(src);assert h(b)==rec['sha256'] and len(b)==rec['bytes']
   files[url]=b
   total=rec['decodedSamples']; assert type(total) is int and total==rec['pcmSamples']
   brief[gid][mode]={'path':src,'url':url,'sha256':h(b),'bytes':len(b),'samples48k':total}
   phases=receipt[mode+'Phases']
   assert len(phases)==len(m[mode])
   local=0; show=False; markers=[]; closing_seen=False
   for ph,expected in zip(phases,m[mode]):
    p=ph['phase']; lo,hi=ph['startFrame48k'],ph['endFrame48k']
    assert (ph['phase'],ph.get('question'),ph.get('text'))==(expected['phase'],expected.get('question'),expected.get('text'))
    assert type(lo) is type(hi) is int and local==lo<=hi<=total
    if expected.get('frames48k') is not None:assert hi-lo==expected['frames48k'],(gid,mode,p)
    local=hi
    if p in ('show-unscored-example','hide-unscored-example'):
     assert gid=='t17-g001' and mode=='formal' and hi==lo
     show=p.startswith('show-'); markers.append(p); continue
    assert hi>lo
    if mode=='practice': continue
    frame=dict(groupId=gid,part=part,at=(absolute+lo)/RATE,duration=(hi-lo)/RATE,
      role='intro' if gid=='t17-g001' and p=='edge-lead' else phase_roles[p],kind='silence' if p in silence else 'audio')
    if frame['kind']=='audio':frame.update(src=url,start=lo/RATE,end=hi/RATE)
    if show and frame['kind']=='silence':frame['displayRole']='example'
    if p=='closing':closing_seen=True
    if p=='edge-tail' and closing_seen:frame['displayRole']='closing'
    if p in ('question-stem','response'):
     n=ph['question'];assert n in route['questionNumbers'];frame['questionId']=q[n]['id']
     if p=='response':response.append((n,hi-lo))
    frames.append(frame)
   assert local==total and not show
   if gid=='t17-g001' and mode=='formal':assert markers==['show-unscored-example','hide-unscored-example']
   assert phases[0]['phase']=='edge-lead' and phases[0]['endFrame48k']==96000 and phases[-1]['phase']=='edge-tail' and phases[-1]['startFrame48k']==total-96000
   if mode=='practice':item.update(audio=url,audioStart=0,audioEnd=total/RATE,duration=total/RATE)
   else:
    groupaudio[gid]=dict(src=url,duration=total/RATE,totalSamples=total)
    absolute+=total
 assert len(assets)==10 and len(files)==118 and response==[(n,384000 if n!=100 else 480000) for n in range(1,101)]
 assert [x['role'] for x in frames[-3:]]==['answer','closing','gap']
 plan=dict(schemaVersion=1,testId='test-17',audioEdition='toeic-1',sampleRate=RATE,totalSamples=absolute,duration=absolute/RATE,
 formalExample=dict(image=assets[example],alt='Formal listening example photograph.'),groupAudio=groupaudio,frames=frames)
 pack=dict(schemaVersion=1,testId='test-17',revision=1,title=a.title,subtitle=a.subtitle,questions=qs,groups=gs,listeningPlan=plan)
 shutil.copytree(base,site,symlinks=False)
 for page in ('index.html','question-debug.html'):
  if (site/page).exists(): assert (site/page).resolve().is_relative_to(site)
 for dest,b in files.items(): store(site/dest,b)
 # Preserve exact authoring bytes for source-bound validator, separate from runtime pack.
 dat=site/'data'
 store(dat/'test-17.json',(json.dumps(pack,ensure_ascii=False,separators=(',',':'))+'\n').encode())
 sys.path.insert(0,str(root/'tools'))
 import add_pack
 assert add_pack.main([str(dat/'test-17.json'),'--site-dir',str(site)])==0
 store(site.parent/(site.name+'-build-proof.json'),json.dumps(dict(deliveryCommit=DELIVERY,questionLockGitBlob=LOCK,sourceQuestionLockCommit=lock['sourceCommit'],audioSourceLockCommit=LOCKCOMMIT,private=True,
    formalSamples48k=absolute,formalSeconds=absolute/RATE,frames=len(frames),packSha256=h((dat/'test-17.json').read_bytes()),groups=brief,visuals=assets),indent=2).encode())
if __name__=='__main__':main()
