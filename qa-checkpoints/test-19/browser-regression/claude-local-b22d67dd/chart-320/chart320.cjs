// usage: node chart320.cjs SITEPORT OUTDIR TESTID FIRSTQ1,FIRSTQ2   Ordinary Section Practice > Listening at 320 px.
const {launch}=require('./lib.cjs');const fs=require('fs'),path=require('path');
const [,,sp,outdir,tid,firsts]=process.argv;const origin='http://127.0.0.1:'+sp;const startUrl=origin+'/index.html';
let KILL=null;
(async()=>{
 const L=await launch({kase:tid+'-chart320',outdir,startUrl});KILL=L.kill;const {A,cdp,sleep,log}=L;const res=[];
 await cdp(A,async({ev,click,send})=>{
  await send('Emulation.setDeviceMetricsOverride',{width:320,height:640,deviceScaleFactor:1,mobile:false});await sleep(800);
  log('viewport',await ev('JSON.stringify([innerWidth,innerHeight,document.documentElement.clientWidth])'));
  const shot=async n=>{const r=await send('Page.captureScreenshot',{format:'png'});fs.writeFileSync(path.join(outdir,tid+'-chart320-'+n+'.png'),Buffer.from(r.result.data,'base64'))};
  await click('document.querySelector(\'[data-action="test-pick"][data-test="'+tid+'"]\')');await sleep(1200);
  await click('document.querySelector(\'[data-action="test-listening"][data-test="'+tid+'"]\')');await sleep(2500);
  log('started',await ev('document.getElementById("main").innerText.slice(0,160).split(String.fromCharCode(10)).join(" / ")'));
  const go=async n=>{await click('document.querySelector(\'[data-action="question-grid"]\')');await sleep(900);
   const label=await ev('JSON.stringify([...document.querySelectorAll(\'[data-action="jump"]\')].slice(-6).map(b=>[b.innerText,JSON.stringify(b.dataset)]))');log('grid tail',label);
   await click('document.querySelector(`[data-action="jump"][data-index="'+(+n-1)+'"]`)');await sleep(1800)};
  const M='(()=>{const d=document.querySelector("details[data-quiz-chart]");const r=d&&d.querySelector(\'[role="region"]\');const im=r&&r.querySelector("img");const e=document.documentElement;return {chart:d?d.dataset.quizChart.split(":").pop():null,open:d?d.open:null,left:r?r.scrollLeft:null,top:r?r.scrollTop:null,client:r?r.clientWidth:null,scroll:r?r.scrollWidth:null,imgW:im?im.getBoundingClientRect().width:null,natural:im?im.naturalWidth:null,rootClient:e.clientWidth,rootScroll:e.scrollWidth,bodyScroll:document.body.scrollWidth,answers:[...document.querySelectorAll(\'button[data-action="answer"].selected,button[data-action="answer"][aria-pressed="true"],button[data-action="answer"][aria-checked="true"]\')].map(b=>b.dataset.question+":"+b.dataset.option)}})()';
  const m=async tag=>{const v=await ev(M);res.push({tag,...v});log(tag,JSON.stringify(v));return v};
  const opt=(q,o)=>'[...document.querySelectorAll(\'button[data-action="answer"]\')].find(b=>b.dataset.question==='+JSON.stringify(q)+'&&b.dataset.option==='+JSON.stringify(o)+')';
  let prev=null;
  for(const f of firsts.split(',')){
   await go(f);const q=tid.replace('test-','t')+'-q'+String(f).padStart(3,'0');
   const a=await m(q+' arrived');if(prev&&a.open)log('NOTE chart open on arrival');
   await shot(q+'-closed');
   await click('document.querySelector("details[data-quiz-chart] summary")');await sleep(700);await m(q+' opened');
   // pan with trusted input: wheel over the chart
   const box=JSON.parse(await ev('(()=>{const r=document.querySelector("details[data-quiz-chart] [role=region]");r.scrollIntoView({block:"center"});const b=r.getBoundingClientRect();return JSON.stringify([b.x+b.width/2,b.y+b.height/2])})()'));
   await send('Input.dispatchMouseEvent',{type:'mouseWheel',x:box[0],y:box[1],deltaX:180,deltaY:0});await sleep(900);
   await m(q+' panned');await shot(q+'-panned');
   await click(opt(q,'A'));await sleep(900);await m(q+' answered A');
   await click(opt(q,'B'));await sleep(900);await m(q+' changed to B');await shot(q+'-changed');
   const q2=q.slice(0,-3)+String(+f+1).padStart(3,'0');await click(opt(q2,'C'));await sleep(900);await m(q2+' answered C (same group)');
   prev=f;
  }
  // back to the first group: no carried-over state
  await go(firsts.split(',')[0]);await m('back to first group');
  // manual close stays closed after answering
  const q=tid.replace('test-','t')+'-q'+String(firsts.split(',')[0]).padStart(3,'0');
  if(await ev('!document.querySelector("details[data-quiz-chart]").open')){await click('document.querySelector("details[data-quiz-chart] summary")');await sleep(500)}
  await click('document.querySelector("details[data-quiz-chart] summary")');await sleep(500);await click(opt(q,'C'));await sleep(900);await m('manually closed, then answered');
 });
 fs.writeFileSync(path.join(outdir,tid+'-chart320.json'),JSON.stringify(res,null,1));
 L.meta({method:'Headful off-screen Chrome, device metrics override 320x640, dsf 1. Trusted CDP input for clicks and the horizontal wheel pan. Ordinary Section Practice > Listening, no diagnostic mode.'});L.kill();await sleep(500);process.exit(0);
})().catch(e=>{console.error(e);KILL&&KILL();setTimeout(()=>process.exit(1),500)});
