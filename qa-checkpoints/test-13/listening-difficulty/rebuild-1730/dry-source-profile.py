#!/usr/bin/env python3
import json,pathlib,hashlib,re,sys,collections
D=pathlib.Path(sys.argv[1]); P=pathlib.Path('/workspace/shared')
def read(x):return json.loads(x.read_bytes())
def sha(x):return hashlib.sha256(x.read_bytes()).hexdigest()
word=re.compile(r"[\w]+(?:['’][\w]+)*",re.UNICODE)
f=[D/f'part-{i}.json' for i in range(1,5)];parts=[read(x) for x in f]
pin=P/'t13-recording-prereqs-provenance-draft.json'; rp=read(pin); roles=rp['roles']['roleBindings']
models={(r['group'],r['roleGender'],r['locale']):r['modelVoice'] for r in roles}
groups={g['id']:g for part in parts for g in part['groups']};qs=sorted((q for part in parts for q in part['questions']),key=lambda q:q['number'])
assert [q['number'] for q in qs]==list(range(1,101)) and len(groups)==54 and len({q['id'] for q in qs})==100
chart=[q['number'] for q in qs if q.get('usesGraphic')]
assert chart==[68,95],chart
len_by=collections.Counter();turns_by=collections.Counter();violations=[];selected=set();groups_detail=[]
for gid,g in groups.items():
 q=[x for x in qs if x['groupId']==gid]; assert len(q)==(1 if g['part']<3 else 3)
 t=g['turns']; v={a['speaker']:a for a in g['audioSpeakers']}
 for i,row in enumerate(t):
  if row['speaker'] not in v:
   violations.append(dict(kind='unmapped-speaker-token',group=gid,row=i+1,tokens=list(v),got=row['speaker']));continue
  r=v[row['speaker']]
  sex='F' if row.get('voice')=='female' else 'M' if row.get('voice')=='male' else row['speaker']
  k=(gid,sex,r['locale']); vm=models.get(k)
  if not vm:violations.append(dict(kind='unmapped-recording-model',group=gid,row=i+1,lookup=k))
  else:selected.add(k)
  if not isinstance(row.get('zh'),str) or not row['zh'].strip():violations.append(dict(kind='missing-ZH',group=gid,row=i+1))
 if g['part']<3:
  rs=t if g['part']==1 else t[1:]
  spoken=[re.sub(r"^(?:Option )?[A-D][.．]\s*","",r['text']) for r in rs]; expected=[x['text'] for x in q[0]['options']]
  if spoken!=expected:violations.append(dict(kind='spoken-vs-written-options',group=gid,expected=expected,spoken=spoken))
  if len(t)!=(4 if g['part']==1 else 4):violations.append(dict(kind='unexpected-per-group-rows',group=gid,rows=len(t)))
 bucket=g['part'];words=sum(len(word.findall(row['text'])) for row in t)
 # T12 phase structure: one rubric cue per group, range plus independent per-item cues for 3/4;
 # number syllables deliberately estimated generously at two word-equivalents.
 formalCueWords=3 if bucket<3 else (13+2*len(q)+sum(len(word.findall(x['prompt'])) for x in q))
 len_by[bucket]+=words+formalCueWords
 turns_by[bucket]+=len(t)-1+1
 groups_detail.append(dict(group=gid,part=bucket,rows=len(t),sharedWordCount=words,estimatedCueEquivalentWords=formalCueWords,orderedQuestions=[x['number'] for x in q]))
extra=sum(len(word.findall(x['en'])) for x in rp['introAndCloseDraft'])
example_w=55  # reasonable sizing only, no actual audio expected
secsFixed=54*4+99*8+10+4+0.35*(sum(turns_by.values())+3)
wh=sum(len_by.values())+extra+example_w
o=dict(state='dry-estimate only; not a manuscript, measured runtime, lock or recording acceptance',sourceSHA256={x.name:sha(x) for x in f},prerequisitesSHA256=sha(pin),groups=54,scored=100,expectedFiles=108,parts={str(i):dict(groupCount=sum(g['part']==i for g in groups.values()),speechAndCueWordEquivalents=len_by[i]) for i in range(1,5)},illustrativeSecondsAtWordsPerMinute={rpm:round(secsFixed+60*wh/rpm,3) for rpm in (130,145,160,175,190)},fixedNominalSeconds=round(secsFixed,3),countedWordEquivalents=wh,roleMappingsUsed=len(selected),modelInvoked=False,chartQuestions=chart,violations=violations,groupsProfile=groups_detail,note='Once owner recordings are delivered, actual decoded 48k sample totals including true cadence determine timing. This estimate is only a preflight heuristic. No owner handoff before all content and structure gates.')
out=P/'t13-prelock-dry-profile-1720b.json';out.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:o[k] for k in ('parts','illustrativeSecondsAtWordsPerMinute','countedWordEquivalents','roleMappingsUsed','violations')},ensure_ascii=False,indent=2))
