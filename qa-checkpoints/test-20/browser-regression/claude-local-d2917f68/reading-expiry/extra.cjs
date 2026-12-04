// usage: TITLE=.. ANS=C,A node extra.cjs reload|homeexpiry|homeexpiry-reload TEST SITEPORT WITNESSPATH OUTDIR
const {launch}=require('./lib.cjs');const fs=require('fs'),path=require('path');
const [,,mode,tnArg,sp,wit,outdir]=process.argv;const tn=String(tnArg).replace(/^t/i,"");const RE=mode==='homeexpiry-reload';const [a1,a2]=(process.env.ANS||'').split(',');const origin='http://127.0.0.1:'+sp;
const title=process.env.TITLE;if(!title)throw Error('TITLE');
const kase='t'+tn+'-'+mode;
const startUrl=origin+(mode==='reload'?'/visibility-qa.html':'/last-listening-qa.html');
const PLAY='document.querySelector(".audio-play")';
(async()=>{
 const L=await launch({kase,outdir,startUrl});const {A,cdp,get,sleep,log}=L;
 const W=JSON.parse(await get('/json/new?'+encodeURI(origin+wit),'PUT'));await sleep(1200);await get('/json/activate/'+A.id);await sleep(1200);
const dbJs='(async()=>{const r=indexedDB.open("shift-english-lab-v1");const d=await new Promise((a,b)=>{r.onsuccess=()=>a(r.result);r.onerror=()=>b(r.error)});const v=await new Promise((a,b)=>{const q=d.transaction("kv").objectStore("kv").get("state");q.onsuccess=()=>a(q.result);q.onerror=()=>b(q.error)});d.close();const s=v||{};const ac=s.active;return JSON.stringify({active:ac?{id:ac.id,phase:ac.examPhase,index:ac.index,answers:ac.answers,deadline:ac.sectionDeadline||null,used:ac.audioUsed}:null,sessions:(s.sessions||[]).map(x=>({id:x.id,total:x.total,correct:x.correct,answered:x.answered,answers:x.answers,title:x.title,mode:x.mode})),attempts:(s.attempts||[]).length,attemptsHead:(s.attempts||[]).slice(0,4).map(a=>[a.questionId,a.selected,a.correct])})})()';
 const db=async()=>JSON.parse(await cdp(W,({ev})=>ev(dbJs)));const dbs=async()=>JSON.stringify(await db());
 const save=async tag=>{const name=await cdp(W,({ev})=>ev('(async()=>{const k=Object.keys(localStorage).find(k=>k.startsWith("shift-private"));const r=await fetch("/_save",{method:"POST",body:localStorage.getItem(k)});return r.status+" "+await r.text()})()'));log('saved raw',tag,name)};
 const st=()=>cdp(A,({ev})=>ev('JSON.stringify([document.visibilityState,document.getElementById("audio-player").currentSrc.split("/").pop(),document.getElementById("audio-player").currentTime,document.getElementById("audio-player").paused,document.getElementById("main").innerText.slice(0,160)])'));
 if(mode==='reload'){
  await cdp(A,async({click})=>click('(()=>{const bs=[...document.querySelectorAll("button")].filter(b=>/full test/i.test(b.innerText));return bs.find(b=>{let p=b;for(let i=0;i<6&&p;i++){p=p.parentElement;if(p&&p.innerText.includes('+JSON.stringify(title)+')&&p.querySelectorAll("button").length<6)return true}})||null})()'));
  await sleep(2000);await cdp(A,async({click})=>click('[...document.querySelectorAll("dialog[open] button")].find(b=>b.innerText.trim()==="Start Test")'));await sleep(3000);
  await cdp(A,async({click})=>click(PLAY));await sleep(55000);log('before reload',await st());await save('before');
  log('stored',await dbs());
  await cdp(A,async({send})=>send('Page.reload'));await sleep(5000);log('after reload, untouched',await st());await sleep(6000);log('after reload 6 s later',await st());log('stored',await dbs());
  await cdp(A,async({click})=>click(PLAY));await sleep(3000);log('resumed',await st());
  const deadline=Date.now()+120000;let prev='';while(Date.now()<deadline){const j=JSON.parse(await st());if(/g002/.test(j[1])){log('g002 src',JSON.stringify(j));break}await sleep(250)}
  await sleep(4000);log('in g002',await st());log('stored',await dbs());await save('after');
 }else{
  if(!a1||!a2)throw Error('ANS');const ans={101:a1,102:a2};
  await cdp(A,async({click})=>click('document.getElementById("qa-start-last")'));await sleep(3000);let ok=false;for(let i=0;i<6&&!ok;i++){await cdp(A,async({click})=>click(PLAY));await sleep(2500);ok=await cdp(A,({ev})=>ev('!document.getElementById("audio-player").paused&&document.getElementById("audio-player").currentTime>0'));log('play try',i+1,'running',ok)}if(!ok)throw Error('audio did not start');
  const end=Date.now()+260000;while(Date.now()<end){const t=await cdp(A,({ev})=>ev('document.getElementById("main").innerText.includes("Part 5 · Q101")'));if(t)break;await sleep(500)}
  for(let i=0;i<40;i++){if(await cdp(A,({ev})=>ev("!!document.querySelector('button[data-action=answer]')&&!document.getElementById('modal').open")))break;await sleep(500)}await sleep(1500);await save('listening');
  const id=n=>'t'+tn+'-q'+n;
  for(const n of [101,102]){if(n===102){await cdp(A,async({click})=>click("document.querySelector('[data-action=next-question]')"));await sleep(1500)}await cdp(A,async({click})=>click('[...document.querySelectorAll(\'button[data-action="answer"]\')].find(b=>b.dataset.question==='+JSON.stringify(id(n))+'&&b.dataset.option==='+JSON.stringify(ans[n])+')'));await sleep(1500)}
  await sleep(1500);const d0=await db();log('answers',JSON.stringify([d0.active.answers,new Date(d0.active.deadline).toISOString()]));
  const dl=d0.active.deadline;
  await cdp(A,async({click})=>click('[...document.querySelectorAll("button")].find(b=>b.innerText.trim()==="Practice Home")'));await sleep(2000);
  log('on home',await cdp(A,({ev})=>ev('JSON.stringify([document.visibilityState,document.getElementById("main").innerText.slice(0,120)])')),await dbs());
  if(process.argv[7]==='smoke'){L.kill();await sleep(500);process.exit(0)}
  const left=dl-Date.now();log('wait until deadline',Math.round(left/1000),'s');while(dl-Date.now()>20000){await sleep(Math.max(0,Math.min(30000,dl-20000-Date.now())));await get('/json/version').catch(x=>{log('BROWSER GONE',String(x.code||x));process.exit(2)})}
  const OBS='(()=>{window.__obs=[];let last="";const tick=()=>{const d=document.getElementById("modal");const t=document.getElementById("formal-expiry-title");const cur=JSON.stringify({open:!!(d&&d.open),title:t?t.textContent:null,main:document.getElementById("main").innerText.slice(0,40)});if(cur!==last){last=cur;window.__obs.push({mono:performance.now(),wall:Date.now(),...JSON.parse(cur)})}};new MutationObserver(tick).observe(document.documentElement,{subtree:true,childList:true,attributes:true,attributeFilter:["open"]});setInterval(tick,20);tick();return true})()';
  await cdp(A,async({ev})=>ev(OBS));log('observer on',await cdp(A,({ev})=>ev('JSON.stringify([document.visibilityState,document.hasFocus()])')));
  await sleep(Math.max(0,dl-Date.now()));log('deadline passed, [visibility, focus, main]:',await cdp(A,({ev})=>ev('JSON.stringify([document.visibilityState,document.hasFocus(),document.getElementById("main").innerText.slice(0,60)])')));
  // wait for the notice
  const t1=Date.now()+20000;let opened=false;while(Date.now()<t1){const o=await cdp(A,({ev})=>ev('JSON.stringify(window.__obs)'));if(JSON.parse(o).some(x=>x.open&&/Reading/.test(x.title||''))){opened=true;break}await sleep(60)}
  log('notice opened',opened,await cdp(A,({ev})=>ev('JSON.stringify([document.getElementById("main").innerText.slice(0,60),document.getElementById("modal-content").innerText.slice(0,160)])')));
  const try1=await cdp(A,({ev})=>ev('(()=>{const d=document.getElementById("modal");return JSON.stringify({closedby:d.getAttribute("closedby"),open:d.open})})()'));log('dialog',try1);
  if(RE){ // reload during the notice
   await sleep(1200);log('obs before reload',await cdp(A,({ev})=>ev('JSON.stringify(window.__obs)')));
   // observer is installed at document start of the reloaded page, so the notice's real opening is seen
   await cdp(A,async({send})=>{await send('Page.enable');await send('Page.addScriptToEvaluateOnNewDocument',{source:'(()=>{window.__obs=[];let last="";const tick=()=>{const d=document.getElementById("modal"),t=document.getElementById("formal-expiry-title"),m=document.getElementById("main");if(!d)return;const cur=JSON.stringify({open:!!d.open,title:t?t.textContent:null,main:m?m.innerText.slice(0,40):null});if(cur!==last){last=cur;window.__obs.push({mono:performance.now(),wall:Date.now(),...JSON.parse(cur)})}};new MutationObserver(tick).observe(document,{subtree:true,childList:true,attributes:true,attributeFilter:["open"]});setInterval(tick,20)})()'});await send('Page.reload');await sleep(4000)});
   log('reloaded with document-start observer; stored',await dbs());
  }
  await sleep(14000);log('obs',await cdp(A,({ev})=>ev('JSON.stringify(window.__obs)')));
  const fin=async()=>JSON.stringify({dom:await cdp(A,({ev})=>ev('document.getElementById("main").innerText.slice(0,260)')),stored:await db()});
  log('result',await fin());
  await cdp(A,async({send})=>send('Page.reload'));await sleep(7000);
  log('after final reload',await fin(),await cdp(A,({ev})=>ev('JSON.stringify([document.getElementById("modal").open])')));
  await sleep(8000);log('15 s later',await fin());
 }
 L.meta({method:'Separate temporary-profile Chrome, headful, off-screen, muted, real audio at 1x. Real wall clock; deadlines not altered. CDP used for clicks, Page.reload and reading state (Runtime.evaluate of globals); for homeexpiry a read-only in-page observer (MutationObserver + 20 ms poll) was installed 20 s before the deadline and again after the reload.',mode,test:tn});
 L.kill();await sleep(800);process.exit(0);
})().catch(e=>{console.error(e);process.exit(1)});
