const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const b=fs.readFileSync(process.argv[2],'utf8');
const sha=crypto.createHash('sha256').update(b).digest('hex');
assert.equal(sha,'4832e0c129c2f712ddc55e96de29441043a19f9841b24701e866f3b0177bf66b');
const between=(a,z)=>{const i=b.indexOf(a),j=b.indexOf(z,i+1);assert(i>=0&&j>i,a);return b.slice(i,j)};
const src=between('const formalExpiryNotices=',"document.getElementById('modal').addEventListener('cancel'");
const visibility=between("document.addEventListener('visibilitychange',()=>{\n const s=state.active;", "for(const ev of ['timeupdate','loadedmetadata','play','pause','ended'])");
const clock=between('function beginReadingClock(', 'function questionReference(');
const resume=between('async function resume(){','\n');
const restore=between('function restoreListeningTabPoint(','\nwindow.addEventListener');
const countdown=between('let formalCountdown=null;', 'function timerText(s,left=');
const answerGuard=between('async function action(name,el){',"if(name==='dismiss-page-error')")+'answerWriteAllowed();}';
const score=between('async function finishSession(force=false){','function questionGrid(')+between('function sessionOutcomes(','function resultPage(')+between('function recordAnswer(','\n');
const refreshTick=between('setInterval(()=>{\n const s=state.active;','async function bootDiagnostic(){');
const dismiss=between("document.getElementById('modal').addEventListener('cancel'",'function groupReady(');
assert(src.includes('LISTENING_NOTICE_MS=5050, READING_NOTICE_MS=5050, NOTICE_MIN=5000'));
assert(src.includes('noticeVisibleMs(pending)<LISTENING_NOTICE_MS')&&src.includes('performance.now()-pending.openedAt<NOTICE_MIN'));
assert(visibility.includes('syncListeningNotice(notice)')&&resume.includes('runFormalGroup(g,{prepareOnly:true})'));
function env({phase='listening',hidden=false,terminal=true,r='quiz',openCost=0,saved=null,m=1000,w=10000,realScore=false}={}){
 let interval,mono=m,wall=w,title=null,effect=0,submits=0,stops=0,timers=[],events={},modalEvents={},networkPoint=60,replies=[],starts=0,prepares=[];
 const d={open:false,attrs:{},showModal(){this.open=true;},close(){this.open=false;},setAttribute(k,v){this.attrs[k]=v;},removeAttribute(k){delete this.attrs[k];},addEventListener(k,f){modalEvents[k]=f}};
 const s=saved||{id:'clip',mode:'exam',examVersion:2,examPhase:phase,questionIds:['Q100','Q101'],index:phase==='listening'?0:1,startedAt:1,listeningStartedAt:1,audioEdition:'toeic-1',contentVersion:'lock',answers:{Q100:'B'},audioUsed:{g098:{status:terminal?'ended':'interrupted',frame:0,offset:62}},testIds:['test-16'],sectionDeadline:10000,deadline:10000};
 const frame={duration:140};
 const dstorage=new Map;
 const lookup=id=>({id,part:id==='Q100'?4:5,groupId:id==='Q100'?'g098':'r101',testId:'test-16',answer:'B',topic:'workplace'});
 if(realScore){s.questionIds.push('Q102');s.answers.Q101='A';s.submitted={};s.title='Synthetic test';}
 const c={state:{active:s,attempts:[],sessions:[],stats:{}},route:r,document:{hidden,getElementById(id){return id==='modal'?d:id==='formal-expiry-title'?title:null;},addEventListener(k,f){events[k]=f;}},
  window:{scrollTo(){}},setInterval:f=>{interval=f;},guestBackupApplying:false,guestRejectedAutoSubmit:null,accountActiveConflict:false,syncOwner:null,lastResult:null,resumeEnv:null,diagnostic:false,formal:q=>!!q&&q.mode==='exam'&&q.examVersion===2,listening:q=>!!q&&q.examPhase==='listening',now:()=>wall,performance:{now:()=>mono},
  sessionQuestion:lookup,questionByActive:()=>lookup(s.questionIds[s.index]),sessionGroup:id=>({id}),groupFrames:()=>[frame],frameSignature:()=> 'sig',
  resumePosition:(u,frames)=>({frame:u.frame,offset:u.offset}),listeningTimelineSeconds:()=>networkPoint,
  scopedKey:k=>k,LISTENING_TAB_KEY:'point',sessionStorage:{getItem:k=>dstorage.get(k)||null,removeItem:k=>dstorage.delete(k)},
  modal(){title={focus(){},removeAttribute(k){if(k==='id')title=null;}};mono+=openCost;wall+=openCost;d.showModal();starts++;},closeModal:()=>d.close(),
  setTimeout:(f,ms)=>{timers.push({f,ms});return timers.length},stopAudio:()=>{stops++;},persist:async()=>{effect++;},updateExamClock(){},busy:false,guestSubmitPending:false,
  answerWriteAllowed:()=>{effect++;},withBusy:f=>{replies.push(f());},pinnedFor:()=>true,finishSession:async()=>{submits++},loadTest:async()=>{},prepareResume:async()=>{},notify(){},render(){},mobileNav:false,
  runFormalGroup:(g,o)=>{prepares.push({group:g.id,prepareOnly:o.prepareOnly,offset:s.audioUsed[g.id]?.offset});},
  cancelPracticePosition(){},player:{pause(){throw Error('unexpected player pause');}},syncAudioUI(){}};
 vm.createContext(c);
 vm.runInContext(src+clock+restore+countdown+resume+'\n'+visibility+dismiss+'\n'+answerGuard+refreshTick,c);
 if(realScore)vm.runInContext(score,c);
 const call=x=>vm.runInContext(x,c);
 return {c,s,d,call,events,modalEvents,timers,set:(m,w)=>{mono=m;wall=w},see:(isHidden)=>{c.document.hidden=isHidden;events.visibilitychange();},
  tick:()=>interval(),
  adv:()=>call('advanceExpiredFormalPhase()'),begin:()=>call('beginFormalExpiry(state.active)'),
  fakePoint:x=>dstorage.set('point',JSON.stringify(x)),network:v=>{networkPoint=v},snap:()=>({submits,stops,effect,starts,prepares}),
  flush:async()=>Promise.all(replies),stateCopy:()=>JSON.parse(JSON.stringify(s))};
}
const results=[];
async function test(name,f){await f();results.push(name);}
(async()=>{
 await test('foreground listening: stale zero alone does not expire, natural ending locks, 4999/5000/5049 hold, 5050 transitions once',async()=>{
  const a=env({terminal:false});a.network(0);assert(!a.call('formalClockExpired(state.active)'));a.s.audioUsed.g098.status='ended';a.tick();assert(a.d.open);assert.equal(a.s.examPhase,'listening');
  for(const d of [4999,5000,5049]){a.set(1000+d,10000+d);a.adv();assert.equal(a.s.examPhase,'listening');assert(a.d.open);}
  a.set(6050,15050);a.adv();await a.flush();a.adv();assert(!a.d.open);assert.equal(a.s.index,1);assert.equal(a.s.sectionDeadline,4515050);assert.equal(a.s.answers.Q100,'B');
 });
 await test('hidden listening natural EOF waits for return before displaying and accumulating',async()=>{
  const a=env({hidden:true});a.tick();assert(!a.d.open);a.set(11000,20000);a.tick();assert.equal(a.s.examPhase,'listening');
  a.see(false);a.tick();assert(a.d.open);a.set(16049,25049);a.tick();assert(a.d.open);
  a.set(16050,25050);a.tick();await a.flush();assert.equal(a.s.examPhase,'reading');
 });
 await test('re-hide after 1500 visible ms: background never advances, plus resumed 3550ms completes',async()=>{
  const a=env();a.tick();a.set(2500,11500);a.see(true);a.set(8500,17500);a.tick();assert(a.d.open);assert.equal(a.s.examPhase,'listening');
  a.see(false);a.tick();a.set(11999,20999);a.tick();assert(a.d.open); // 4999ms cumulative
  a.set(12000,21000);a.tick();assert(a.d.open); // 5000ms cumulative, release buffer still applies
  a.set(12050,21050);a.tick();await a.flush();assert.equal(a.s.examPhase,'reading');
 });
 await test('multiple hides and out-of-order old timeouts cannot skip foreground budget',async()=>{
  const a=env();a.tick();let m=1000,w=10000;
  for(let i=0;i<5;i++){m+=500;w+=500;a.set(m,w);a.see(true);m+=6000;w+=6000;a.set(m,w);a.tick();assert(a.d.open);a.see(false);a.tick();}
  a.set(m+2549,w+2549);a.tick();assert(a.d.open);
  a.set(m+2550,w+2550);a.tick();await a.flush();assert.equal(a.s.examPhase,'reading');
 });
 await test('notice cancellation (Escape/dialog cancel) is prevented by exact event hooks',()=>{
  const a=env();a.tick();assert.equal(a.d.attrs.closedby,'none');let n=0,s=0;
  a.modalEvents.cancel({preventDefault(){n++}});
  a.modalEvents.keydown({key:'Escape',preventDefault(){n++},stopPropagation(){s++}});
  assert.equal(n,2);assert.equal(s,1);assert(a.d.open);
 });
 await test('reading lock uses original deadline; 4999 monotonic ms not enough, exact 5000 can release when wall buffer met',async()=>{
  const a=env({phase:'reading',openCost:20,m:1000,w:9999});assert(!a.call('formalClockExpired(state.active)'));
  await a.call("action('answer',{})");const permitted=a.snap().effect;a.set(1001,10000);assert(a.call('formalClockExpired(state.active)'));await a.call("action('answer',{})");assert.equal(a.snap().effect,permitted);assert(a.d.open);assert.equal(a.s.sectionDeadline,10000);
  a.set(6020,15070);a.tick();assert.equal(a.snap().submits,0);
  a.set(6021,15070);a.tick();await a.flush();a.tick();assert.equal(a.snap().submits,1);assert.equal(a.s.answers.Q100,'B');
 });
 await test('reading wall-clock guard and hidden-after-open do not extend work time; single submit',async()=>{
  const a=env({phase:'reading'});a.tick();a.set(2000,11000);a.see(true);
  a.set(7000,15049);a.tick();assert.equal(a.snap().submits,0);a.set(7001,15050);a.tick();await a.flush();a.tick();assert.equal(a.snap().submits,1);
 });
 await test('simulated storage reload: isolated saved cursor is restored exactly and playback remains prepareOnly',async()=>{
  const before=env({terminal:false});const a=env({saved:before.stateCopy(),r:'home'});a.fakePoint({id:'clip',startedAt:1,version:'lock',edition:'toeic-1',index:0,question:'Q100',group:'g098',frame:0,offset:62.02,signature:'sig'});
  await a.call('resume()');assert.deepEqual(a.snap().prepares,[{group:'g098',prepareOnly:true,offset:62.02}]);assert.equal(a.s.answers.Q100,'B');assert.equal(a.snap().stops,0);
 });
 await test('simulated prompt reload keeps irreversible terminal marker and reopens notice; only one reading transition',async()=>{
  const before=env();before.tick();const a=env({saved:before.stateCopy(),r:'home',m:2000,w:11000});
  await a.call('resume()');assert(a.d.open);assert.equal(a.s.audioUsed.g098.status,'ended');assert.equal(a.snap().prepares.length,0);
  a.set(7049,16049);a.tick();assert.equal(a.s.examPhase,'listening');a.set(7050,16050);a.tick();await a.flush();assert.equal(a.s.index,1);const deadline=a.s.sectionDeadline;
  const read=env({saved:a.stateCopy(),r:'home',m:9000,w:18000});await read.call('resume()');assert.equal(read.s.sectionDeadline,deadline);assert.equal(read.s.answers.Q100,'B');assert.equal(read.snap().submits,0);
 });
 await test('stationary media (slow/buffered/paused timeline) does not charge; no hidden travel is charged',()=>{
  const a=env({terminal:false});assert.equal(a.call('examSeconds(state.active)'),60);
  a.set(31000,40000);assert.equal(a.call('examSeconds(state.active)'),60);
  a.network(58);assert.equal(a.call('examSeconds(state.active)'),58);
  a.see(true);a.network(55);a.set(38000,47000);assert.equal(a.call('examSeconds(state.active)'),58);
  a.see(false);a.network(54);assert.equal(a.call('examSeconds(state.active)'),57);
 });
 await test('Reading expiry from Practice Home, Data and Settings, and saved-question routes displays once before one score',async()=>{
  for(const route of ['home','data','favorites']){
   const a=env({phase:'reading',r:route});a.tick();assert(a.d.open);assert.equal(a.snap().starts,1);
   a.set(5999,14999);a.tick();assert(a.d.open);assert.equal(a.snap().submits,0);
   a.set(6050,15050);a.tick();await a.flush();a.tick();assert.equal(a.snap().submits,1);
   assert.equal(a.snap().starts,1);assert(!a.d.open);
  }
 });
 await test('Reading refresh with saved expired deadline opens notice afresh and does not accept edited answer',async()=>{
  const a=env({phase:'reading',r:'quiz'});a.tick();assert(a.d.open);
  const b=env({saved:a.stateCopy(),r:'quiz',m:2010,w:11010});await b.call('resume()');assert(b.d.open);
  const effects=b.snap().effect;
  await b.call("action('answer',{})");assert.equal(b.snap().effect,effects);
  b.set(7059,16059);b.tick();assert(b.d.open);assert.equal(b.snap().submits,0);
  b.set(7060,16060);b.tick();await b.flush();b.tick();assert.equal(b.snap().submits,1);
 });
 const finding={routes:['home','data','favorites'],outsideQuizReadingNoticeOpens:true,
  note:'Synthetic exact app.js handlers and DOM/clock/storage stand-ins; not browser evidence.'};
 const scored=env({phase:'reading',r:'home',realScore:true});scored.tick();scored.set(6050,15050);scored.tick();await scored.flush();scored.tick();
 const data=JSON.parse(JSON.stringify(scored.c.state));
 assert.equal(data.active,null);assert.equal(data.sessions.length,1);assert.equal(data.sessions[0].correct,1);assert.equal(data.sessions[0].answered,2);assert.equal(data.sessions[0].total,3);assert.deepEqual(data.sessions[0].answers,{Q100:'B',Q101:'A'});
 assert.deepEqual(data.attempts.map(x=>[x.selected,x.correct]),[['B',true],['A',false],[null,false]]);
 finding.scoringWithMockStorage={noticeCount:scored.snap().starts,resultCount:data.sessions.length,answers:data.sessions[0].answers,correct:1,answered:2,total:3,blankCount:1,nextRoute:scored.c.route};
 console.log(JSON.stringify({status:'Deterministic exact-candidate JS source exercise, not native Chrome, physical tab switch or real browser storage/network',sha256:sha,passed:results,known:finding},null,2));
})().catch(e=>{console.error(e);process.exitCode=1});
