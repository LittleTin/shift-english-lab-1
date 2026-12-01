import pathlib,json,copy,collections,hashlib,re
P=pathlib.Path('/workspace/shared')
def read(p):return json.loads(pathlib.Path(p).read_bytes())
o=read('/tmp/t13-listening-all.json'); a=read(P/'t13-original-listening-baseline-100-difficulty-audit.json')
q={i['number']:i for i in o['questions']}; unmodified=copy.deepcopy(q); groups={x['id']:x for x in o['groups']}
evidence={r['n']:dict(level=r['judged'],originalOrRevised='original',case=r['case'],matchedKey=r['match']) for r in a['rows']}
N={'f':'foundation','a':'advanced','i':'intermediate'}
C=[('t13-q051-threshold-refined-draft.json',525,1),('t13-q064-cross-turn-cold-passed-unlocked.json',507,1),('t13-strong-routes-batch-2/Q084-full.json',512,2),('t13-strong-routes-part4-batch-3/Q094-candidate.json',518,1)]
C+=[(f't13-candidates-1650-part4/Q{n:03}-candidate.json',571,i) for i,n in enumerate([86,71,77],1)]
C+=[(f't13-candidates-p2-first-four/Q{n:03}-full.json',577,i) for n,i in [(7,5),(17,7),(21,8)]]
C+=[(f't13-candidates-p2-last-four/Q{n:03}.json',577,i) for n,i in [(23,1),(24,2)]]
C += [('t13-candidates-p2-targeted/Q012.json',580,1),('t13-candidates-p2-targeted/Q027.json',580,2),('t13-candidates-p2-targeted/Q028-v4.json',583,1)]
C=[x for x in C if not ('Q021-' in x[0] or 'Q077-' in x[0])]
C.extend([('t13-novelty-fixes-1700/Q077-v3.json',590,1),('t13-novelty-fixes-1700/Q021-v3.json',590,2),('t13-whole-rebuild-1700-a/G035-full.json',593,1),('t13-whole-rebuild-1700-b/G080-candidate.json',593,2)])
C.append(('t13-whole-rebuild-1700-c/G038-refined-v3.json',599,1))
C += [('t13-whole-rebuild-1700-f/G056-v3.json',605,3),('t13-whole-rebuild-1700-e/G098-candidate.json',602,2)]
C += [('t13-whole-rebuild-1710-g053/draft-bilingual.json',611,3),('t13-whole-rebuild-1710-chart/G068-full.json',608,1),('t13-whole-rebuild-1710-part4/G074-candidate.json',617,1),('t13-whole-rebuild-1710-part4/G089-candidate.json',617,2),('t13-whole-rebuild-1710-g041/G041-full.json',614,1)]
C=[x for x in C if not ('Q077-v3' in x[0] or 'G089-candidate' in x[0])]
C.extend([('t13-target-1710-intermediate/Q078.json',620,2),('t13-target-1710-intermediate/Q090.json',620,3),('t13-whole-rebuild-1710-roles/G059-full.json',611,1),('t13-whole-rebuild-1710-roles/G065-full.json',611,2)])
C=[x for x in C if 'Q084-full' not in x[0]]
C.append(('t13-target-1710-g083/G083-v3.json',626,1))
C=[x for x in C if 'Q071-candidate' not in x[0]]
C.extend([('t13-rebuild-1720-roles/G032-full.json',635,1),('t13-rebuild-1720-roles/G044-full.json',635,2),('t13-rebuild-1720-p2hard/Q010-standalone.json',632,1),('t13-rebuild-1720-p2hard/Q022-standalone.json',632,3),('t13-rebuild-1720-part4/G071-candidate.json',629,1)])
C=[x for x in C if not any(z in x[0] for z in ('t13-q064-cross-turn','Q094-candidate'))]
C.extend([('t13-target-1720-photos/Q001.json',641,1),('t13-target-1720-photos/Q003.json',641,2),('t13-target-1720-roles2/G062-full.json',644,2),('t13-target-1720-part4b/G092-candidate.json',647,1),('t13-target-1720-part4b/G095-candidate.json',647,2)])
C=[x for x in C if not any(z in x[0] for z in ('G056-v3','roles2/G062','roles/G065','part4/G074','Q078.json'))]
C.extend([('t13-caveats-1730/G056.json',662,1),('t13-caveats-1730/G062.json',662,2),('t13-caveats-1730/G065.json',662,3),('t13-rebuild-1730-p2/g020.json',659,3),('t13-target-1730-part4/G074-candidate.json',656,1),('t13-target-1730-part4/G077-candidate.json',656,2)])
C=[x for x in C if not any(z in x[0] for z in ('1710-chart/G068','roles/G059','Q086-candidate'))]
C.extend([('t13-target-1730-mid-own/G047.json',665,1),('t13-target-1730-mid-own/G068.json',665,2),('t13-target-1730-mid-b/G059.json',674,1),('t13-target-1730-086/G086-candidate.json',671,3)])
C.extend([('t13-target-1730-photos/Q002.json',677,1),('t13-target-1730-photos/Q004.json',677,2)])
checks=[]
for f,case,pac in C:
 x=read(P/f); g=x['group'] if 'group' in x else x['groups'][0]
 qs=x.get('questions', [*x.get('unchangedSiblings',[]),x.get('focus')]); qs=sorted(qs,key=lambda z:z['number'])
 BP=P/f't13-cold-packet-{case}-v1.json'; RP=P/(f't13-cold-result-{case}-strict-v1.json' if case==662 else f't13-cold-result-{case}-v1.json'); b=read(BP);r=read(RP); b=b[pac-1] if isinstance(b,list) else b
 if 'rows'in r:
  rr=[w for w in r['rows'] if w['item'].startswith(f'group{pac}-')]
 elif case in (512,518):
  z=r['packets'][pac-1]; rr=[dict(key=k,grade=l) for k,l in zip(z['keys'],z['grades'],strict=True)]
 elif case==525:rr=r['groups'][pac-1]['items']
 else:rr=r['items']
 bt=[t['text'] if isinstance(t,dict) else t for t in b['spokenText']]; gt=[t['text'] for t in g['turns']];assert bt==gt[:len(bt)],(f,bt,gt)
 for z,w,h in zip(qs,b['questions'],rr,strict=True):
  if g['part']!=2: assert z['prompt']==w['prompt'],(f,z['number'],z['prompt'],w['prompt'])
  assert {p['text'] for p in z['options']}=={p['text'] for p in w['options']},(f,w['item'])
  selected=next(p['text'] for p in w['options'] if p['id']==h['key']); original=next(p['id'] for p in z['options'] if p['text']==selected)
  assert original==z['answer'],(f,z['number'],original,z['answer'])
  lv=h.get('grade',h.get('level')).lower(); lv=N.get(lv,lv);assert lv in N.values()
  z['difficulty']=lv
  if z['prompt']!=unmodified[z['number']]['prompt'] or any(a['text']!=b['text'] for a,b in zip(z['options'],unmodified[z['number']]['options'],strict=True)):
   z['revision']=max(z['revision'],2);z['id']=f't13-q{z["number"]:03}-v{z["revision"]}'
  q[z['number']]=z
  evidence[z['number']]=dict(level=lv,originalOrRevised='revised-group',case=case,packetGroup=pac,matchedKey=True)
 groups[g['id']]=g
 sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
 checks.append(dict(group=g['id'],workingSource=f,sourceSHA256=sha(P/f),packet=BP.name,packetSHA256=sha(BP),review=RP.name,reviewSHA256=sha(RP),packetGroup=pac,questions=[z['number'] for z in qs]))
for n,z in q.items():z['difficulty']=evidence[n]['level']
counts=collections.Counter(z['difficulty'] for z in q.values())
assert len(q)==100 and len(groups)==54,counts
save=P/'t13-provisional-content-1740c';save.mkdir(exist_ok=True)
for i in range(1,5):
 t={'state':'provisional-unlocked-not-for-recording','part':i,'groups':[g for g in groups.values() if g['part']==i],'questions':[q[n] for n in sorted(q) if q[n]['part']==i]};(save/f'part-{i}.json').write_text(json.dumps(t,ensure_ascii=False,indent=2)+'\n')
ledger=dict(state='provisional-unlocked-not-for-recording',counts=dict(counts),expected={'advanced':40,'intermediate':50,'foundation':10},netNeeded={k:target-counts[k] for k,target in {'advanced':40,'intermediate':50,'foundation':10}.items()},commitsAsEvidence=checks,perQuestion=evidence,levelCaveat='Not validated for final combined effects, native practice parity, novelty or manuscript; draft selections may change. Q077 restored with qualified A; Q074/Q089 borderline uncertified omitted.')
(save/'ledger.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
print(counts);print([n for n in sorted(q) if q[n]['difficulty']=='advanced']);print(len(checks))
