const {spawn}=require('child_process'),fs=require('fs'),os=require('os'),path=require('path'),http=require('http');
exports.launch=async function({kase,outdir,startUrl,width=1300,height=900}){
 const port=9340+Math.floor(Math.random()*400);const prof=fs.mkdtempSync(path.join(os.tmpdir(),'visprof-'));
 const args=[...(process.env.HEADLESS?['--headless=new']:[]),'--remote-debugging-port='+port,'--user-data-dir='+prof,'--no-first-run','--no-default-browser-check','--mute-audio','--disable-features=CalculateNativeWinOcclusion','--window-position=-2600,100','--window-size='+width+','+height];
 const c=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',[...args,startUrl],{stdio:'ignore'});
 fs.mkdirSync(outdir,{recursive:true});const t0=Date.now();
 const log=(...a)=>{const l='['+((Date.now()-t0)/1000).toFixed(1)+'s] '+a.join(' ');console.log(l);fs.appendFileSync(path.join(outdir,kase+'-runner.log'),l+'\n')};
 const get=(p,m='GET')=>new Promise((r,j)=>{const q=http.request({host:'127.0.0.1',port,path:p,method:m},x=>{let b='';x.on('data',d=>b+=d);x.on('end',()=>r(b))});q.on('error',j);q.end()});
 const sleep=ms=>new Promise(r=>setTimeout(r,ms));
 for(let i=0;i<60;i++){try{await get('/json/version');break}catch{await sleep(250)}}
 const ver=JSON.parse(await get('/json/version'));log('browser',ver.Browser,'case',kase);await sleep(2500);
 const tabs=JSON.parse(await get('/json'));const A=tabs.find(t=>t.type==='page'&&t.url.startsWith(startUrl));
 async function cdp(tab,fn){const s=new WebSocket(tab.webSocketDebuggerUrl);await new Promise((r,j)=>{s.onopen=r;s.onerror=j});let id=0;const pend={};s.onmessage=m=>{const d=JSON.parse(m.data);if(pend[d.id]){pend[d.id](d);delete pend[d.id]}};const send=(method,params={})=>new Promise(r=>{const i=++id;pend[i]=r;s.send(JSON.stringify({id:i,method,params}))});
  const ev=async e=>{const r=await send('Runtime.evaluate',{expression:e,returnByValue:true,awaitPromise:true});if(r.result&&r.result.exceptionDetails)throw Error(JSON.stringify(r.result.exceptionDetails).slice(0,400));return r.result.result.value};
  const click=async sel=>{const b=await ev('(()=>{const e='+sel+';if(!e)return null;e.scrollIntoView({block:"center"});const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2,e.disabled||false]})()');if(!b)throw Error('no element '+sel);for(const type of ['mousePressed','mouseReleased'])await send('Input.dispatchMouseEvent',{type,x:b[0],y:b[1],button:'left',clickCount:1});return b};
  try{return await fn({ev,click,send})}finally{s.close()}}
 const kill=()=>c.kill();
 const meta=extra=>fs.writeFileSync(path.join(outdir,kase+'-browser.json'),JSON.stringify({browser:ver.Browser,userAgent:ver['User-Agent'],case:kase,startUrl,args:args.filter(a=>!a.startsWith('--user-data-dir')),node:process.version,...extra},null,1));
 return {A,cdp,get,sleep,log,kill,ver,meta,prof};
};
