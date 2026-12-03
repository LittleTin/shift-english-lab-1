const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const b=fs.readFileSync(process.argv[2],'utf8');
const src=b.slice(b.indexOf('const formalExpiryNotices='),b.indexOf("document.getElementById('modal').addEventListener('cancel'"));
if(!src.includes('performance.now()-pending.openedAt<LISTENING_NOTICE_MIN'))throw Error('Expiry source anchor mismatch');
function env(isListening, hidden){
 let mono=1000,wall=10000, title=null, next=0, submit=0, stops=0;
 const attr={};const timers=[];
 const d={open:false,showModal(){this.open=true;},close(){this.open=false;},setAttribute(k,v){attr[k]=v;},removeAttribute(k){delete attr[k];}};
 const s={questionIds:['Q100','Q101'],listeningStartedAt:1,audioUsed:{g098:{status:'ended'}},sectionDeadline:0};
 const c={state:{active:s},route:'quiz',document:{hidden,getElementById(id){return id==='modal'?d:id==='formal-expiry-title'?title:null;}},diagnostic:false,formal:()=>true,listening:()=>isListening,
 now:()=>wall,performance:{now:()=>mono},sessionQuestion:id=>id==='Q100'?{part:4,groupId:'g098'}:{part:5,groupId:'r101'},
 modal(){title={focus(){},removeAttribute(k){if(k==='id')title=null;}};d.showModal();},closeModal:()=>d.close(),setTimeout:(f,ms)=>timers.push(ms),stopAudio:()=>{stops++;},
 countdownFor:()=>({left:30}),persist:async()=>{},updateExamClock:()=>{},busy:false,guestSubmitPending:false,
 withBusy:f=>f(),enterReading:async()=>{next++;},pinnedFor:()=>true,finishSession:async()=>{submit++;}};
 vm.createContext(c);vm.runInContext(src,c);const call=x=>vm.runInContext(x,c);
 return {c,d,timers,call,advance(){call('advanceExpiredFormalPhase()');},begin(){call('beginFormalExpiry(state.active)');},
 counts:()=>({next,submit,stops}),set:(m,w)=>{mono=m;wall=w;}};
}
const fg=env(true,false);fg.begin();assert(fg.d.open);assert.equal(fg.timers[0],5050);
fg.set(5999,25000);fg.advance();assert(fg.d.open);assert.equal(fg.counts().next,0);
fg.set(6000,14999);fg.advance();assert(fg.d.open);
fg.set(6050,15050);fg.advance();assert.equal(fg.d.open,false);assert.equal(fg.counts().next,1);
const bg=env(true,true);bg.begin();assert(!bg.d.open);assert.deepEqual(bg.timers,[]);
bg.set(31000,40000);bg.advance();assert.equal(bg.counts().next,0);
bg.c.document.hidden=false;bg.begin();assert(bg.d.open);assert.deepEqual(bg.timers,[5050]);
bg.set(36050,45050);bg.advance();assert.equal(bg.counts().next,1);
const read=env(false,false);read.begin();assert(read.d.open);assert.deepEqual(read.timers,[5000]);
read.set(5999,14999);read.advance();assert.equal(read.counts().submit,0);
read.set(6000,15000);read.advance();assert.equal(read.counts().submit,1);
// Unretested behaviour from the existing patch: a second hide after opening.
const again=env(true,false);again.begin();again.set(2000,11000);again.c.document.hidden=true;again.set(6050,15050);again.advance();assert.equal(again.counts().next,1);
console.log(JSON.stringify({test:"deterministic extracted app functions in Node, simulated visibility and clocks, not native browser witness",sha256:crypto.createHash('sha256').update(b).digest('hex'),passed:["Listening remains open at 4999 monotonic ms even with a wall-clock jump","Listening goes to reading on the visible 5050 ms callback","Hidden completion waits for return before opening or arming countdown","Reading expiry keeps 5000 ms behavior"],edgeCase:"The code can advance while hidden if switched away again after opening; not observed in a browser here."},null,2));
