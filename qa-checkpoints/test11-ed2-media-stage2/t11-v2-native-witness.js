'use strict';
const frame=document.getElementById('under-test'), output=document.getElementById('evidence'), ev=[];
let prev='';
function observe(){const d=frame.contentDocument,a=d?.querySelector('audio'), m=d?.getElementById('modal'), n=d?.getElementById('formal-expiry-title');
 const phase=d?.querySelector('.formal-stage:not([hidden]) h3')?.textContent;
 const heading=d?.querySelector('article:not([hidden]) .panel-head')?.textContent?.trim();
 return {hidden:d?.hidden,notice:m?.open?n?.textContent:null,noticeText:m?.open?d?.getElementById('formal-expiry-message')?.textContent:null,clock:d?.getElementById('timer')?.textContent?.trim(),src:a?.getAttribute('src'),pos:a?.currentTime,paused:a?.paused,ended:a?.ended,stage:phase,question:heading}
}
function show(){output.textContent=JSON.stringify({log:ev,current:observe()},null,2)}
function push(source,name,trust){ev.push({source,name,trust,ms:Math.round(performance.now()),...observe()});show()}
frame.addEventListener('load',()=>{const d=frame.contentDocument,dob=new MutationObserver(()=>{
 const p=observe(), state=JSON.stringify([p.notice,p.stage,p.question]);if(state===prev)return;prev=state;push('render','change',null)
 });dob.observe(d.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:['open','hidden']});
 d.addEventListener('visibilitychange',e=>push('child',e.type,e.isTrusted));
 for(const type of ['ended','playing','pause','error'])d.querySelector('audio')?.addEventListener(type,e=>push('audio',e.type,e.isTrusted));
});
document.addEventListener('visibilitychange',e=>push('parent',e.type,e.isTrusted));
document.getElementById('sample').addEventListener('click',()=>push('manual','sample',null));


const key=new URLSearchParams(location.search).get('seed')||'plain';
const fixture=window.QAFixtures[key];
if(!fixture)throw Error('unknown isolated seed');
if(fixture.active) {
 const a=fixture.active, now=Date.now();
 a.startedAt=now; a.deadline=now+105*60000;
 if(key==='reading') { a.sectionDeadline=now+18000; a.deadline=a.sectionDeadline; }
 if(key==='closing') a.listeningStartedAt=now;
}
sessionStorage.setItem('shift/guest-tab-state/v1',JSON.stringify(fixture));
frame.src='/';
