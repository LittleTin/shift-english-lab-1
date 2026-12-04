// usage: TITLE=.. DUR=<G098 formal seconds> node cases.cjs CASE SITEPORT WITNESSPATH OUTDIR  (CASE: g001 return rehide)
const TITLE=process.env.TITLE,DUR=+process.env.DUR;if(!TITLE||!DUR)throw Error('TITLE/DUR');
const {spawn}=require('child_process'),fs=require('fs'),os=require('os'),path=require('path'),http=require('http');
const [,,kase,sp,wit,outdir]=process.argv;const port=9340+Math.floor(Math.random()*400);
const prof=fs.mkdtempSync(path.join(os.tmpdir(),'visprof-'));const origin='http://127.0.0.1:'+sp;
const startUrl=origin+((kase.endsWith('g001'))?'/visibility-qa.html':'/last-listening-qa.html');
const args=['--remote-debugging-port='+port,'--user-data-dir='+prof,'--no-first-run','--no-default-browser-check','--mute-audio','--disable-features=CalculateNativeWinOcclusion','--window-position=-2600,100','--window-size=1300,900'];
const c=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',[...args,startUrl],{stdio:'ignore'});
const get=(p,m='GET')=>new Promise((r,j)=>{const q=http.request({host:'127.0.0.1',port,path:p,method:m},x=>{let b='';x.on('data',d=>b+=d);x.on('end',()=>r(b))});q.on('error',j);q.end()});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));const t0=Date.now();const log=(...a)=>{const l='['+((Date.now()-t0)/1000).toFixed(1)+'s] '+a.join(' ');console.log(l);fs.appendFileSync(path.join(outdir,kase+'-runner.log'),l+'\n')};
fs.mkdirSync(outdir,{recursive:true});
async function cdp(tab,fn){const s=new WebSocket(tab.webSocketDebuggerUrl);await new Promise((r,j)=>{s.onopen=r;s.onerror=j});let id=0;const pend={};s.onmessage=m=>{const d=JSON.parse(m.data);if(pend[d.id]){pend[d.id](d);delete pend[d.id]}};const send=(method,params={})=>new Promise(r=>{const i=++id;pend[i]=r;s.send(JSON.stringify({id:i,method,params}))});
 const ev=async e=>{const r=await send('Runtime.evaluate',{expression:e,returnByValue:true,awaitPromise:true});if(r.result&&r.result.exceptionDetails)throw Error(JSON.stringify(r.result.exceptionDetails).slice(0,300));return r.result.result.value};
 const click=async sel=>{const b=await ev('(()=>{const e='+sel+';if(!e)return null;e.scrollIntoView({block:"center"});const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2,e.disabled||false]})()');if(!b)throw Error('no element '+sel);for(const type of ['mousePressed','mouseReleased'])await send('Input.dispatchMouseEvent',{type,x:b[0],y:b[1],button:'left',clickCount:1});return b};
 try{return await fn({ev,click,send})}finally{s.close()}}
const act=async t=>{await get('/json/activate/'+t.id)};
(async()=>{
 for(let i=0;i<60;i++){try{await get('/json/version');break}catch{await sleep(250)}}
 const ver=JSON.parse(await get('/json/version'));log('browser',ver.Browser,'| case',kase);
 await sleep(2500);let tabs=JSON.parse(await get('/json'));let A=tabs.find(t=>t.type==='page'&&t.url.startsWith(startUrl));
 const W=JSON.parse(await get('/json/new?'+encodeURI(origin+wit),'PUT'));await sleep(1500);await act(A);await sleep(1500);
 const logs=async()=>JSON.parse(await cdp(W,({ev})=>ev('JSON.stringify(JSON.parse(Object.keys(localStorage).filter(k=>k.startsWith("shift-private")).map(k=>localStorage.getItem(k))[0]||"null"))')));
 const last=async n=>{const l=await logs();return (l&&l.reports||[]).slice(-n)};
 const saveRaw=async()=>{const name=await cdp(W,({ev})=>ev('(async()=>{const k=Object.keys(localStorage).find(k=>k.startsWith("shift-private"));const r=await fetch("/_save",{method:"POST",body:localStorage.getItem(k)});return r.status+" "+await r.text()})()'));log('saved raw',name)};
 const waitFor=async(pred,max,what)=>{const e=Date.now()+max;while(Date.now()<e){const l=await logs();const hit=(l?.reports||[]).find(pred);if(hit)return hit;await sleep(100)}throw Error('timeout waiting '+what)};
 const state=()=>cdp(A,({ev})=>ev('JSON.stringify([document.visibilityState,document.getElementById("audio-player").currentTime,document.getElementById("audio-player").paused,document.getElementById("main").innerText.slice(0,140)])'));
 if(kase.endsWith('g001')){
  const title=TITLE;
  await cdp(A,async({ev,click})=>{const info=await ev('JSON.stringify([...document.querySelectorAll("button")].filter(b=>/full test/i.test(b.innerText)).map(b=>b.innerText+"|"+(b.closest("article,li,section,div[class*=card],div[class*=test]")?.innerText||"").slice(0,80)))');log('full test buttons',info);
   const sel='(()=>{const bs=[...document.querySelectorAll("button")].filter(b=>/full test/i.test(b.innerText));return bs.find(b=>{let p=b;for(let i=0;i<6&&p;i++){p=p.parentElement;if(p&&p.innerText.includes('+JSON.stringify(title)+')&&p.querySelectorAll("button").length<6)return true}})||null})()';
   await click(sel)});
  await sleep(2500);log('after full test',await state());
  await cdp(A,async({ev})=>{log('dialogs',await ev('JSON.stringify([...document.querySelectorAll("dialog[open] button, .audio-play")].map(b=>(b.getAttribute("aria-label")||"")+"|"+b.innerText.slice(0,60)))'))});
  await cdp(A,async({ev,click})=>{log('dialog text',await ev('document.querySelector("dialog[open]")?.innerText.slice(0,200)'));await click('[...document.querySelectorAll("dialog[open] button")].find(b=>b.innerText.trim()==="Start Test")')});
  await sleep(3500);log('after start test',await state());
  await cdp(A,async({ev})=>{log('buttons',await ev('JSON.stringify([...document.querySelectorAll("dialog[open] button, .audio-play")].map(b=>(b.getAttribute("aria-label")||"")+"|"+b.innerText.slice(0,60)))'))});
  process.env.DUMP==='1'&&(c.kill(),process.exit(0));
  await cdp(A,async({click})=>click('document.querySelector(".audio-play")'));
  await sleep(12000);log('playing',await state());
  await act(W);log('hidden 1 start');await sleep(12000);await act(A);await sleep(2500);log('back 1',await state());
  await cdp(A,async({click})=>click('document.querySelector(".audio-play")'));await sleep(1500);log('paused?',await state());
  await act(W);log('hidden 2 start');await sleep(12000);await act(A);await sleep(2500);log('back 2',await state());
  await cdp(A,async({click})=>click('document.querySelector(".audio-play")'));await sleep(6000);log('resumed',await state());
 }else{
  await cdp(A,async({ev,click})=>{await click('document.getElementById("qa-start-last")');await sleep(3000);log('prep',await ev('document.getElementById("qa-last-status").textContent'));});
  await cdp(A,async({ev,click})=>{await click('document.querySelector(".audio-play")')});
  const st=Date.now();await sleep(2500);log('started',await state());
  const switchAt=(DUR-12)*1000, back=27000;
  await sleep(Math.max(0,switchAt-(Date.now()-st)));log('switching away',await state());await act(W);await sleep(back);
  const before=await last(6);log('log before return',JSON.stringify(before.map(x=>[x.type,x.at||x.t||x.ms])).slice(0,400));
  await act(A);log('returned');
  if(kase.endsWith('rehide')){
   await waitFor(x=>x.type==='listening-notice-shown',15000,'notice');await sleep(1500);log('rehide');await act(W);await sleep(8000);await act(A);log('returned again');
  }
  await waitFor(x=>/reading/i.test(x.type),40000,'reading').then(x=>log('reading event',JSON.stringify(x).slice(0,200)),e=>log(String(e)));
  await sleep(2500);log('end',await state());
 }
 await act(W);await saveRaw();
 fs.writeFileSync(path.join(outdir,kase+'-browser.json'),JSON.stringify({browser:ver,userAgent:ver['User-Agent'],case:kase,origin,startUrl,args,node:process.version,method:'Separate temporary-profile Chrome (headful, window off-screen, muted) on the owner PC. Tab switching by browser-level tab activation (DevTools HTTP /json/activate), not by OS mouse on the tab strip. Clicks for start/pause/resume by CDP Input (trusted) on the tested tab while visible; no CDP session is attached to the tested tab while it is hidden.'},null,1));
 c.kill();await sleep(1000);process.exit(0);
})().catch(e=>{log('ERROR',String(e&&e.stack||e));c.kill();process.exit(1)});
