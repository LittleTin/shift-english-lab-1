// Parallel question-pack loading: run the exact loaders from the app.js under test (first argument).
const a=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const app=fs.readFileSync(process.argv[2],'utf8').replace(/\r\n/g,'\n');
const from=app.indexOf('async function loadTest(id){'),to=app.indexOf('function customTest(',from);
a(from>=0&&to>from);
const loaders=app.slice(from,to);
const IDS=Array.from({length:9},(_,i)=>'test-0'+(i+1));
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const unhandled=[];process.on('unhandledRejection',e=>unhandled.push(String(e?.message||e)));
// Synthetic page: every pack script "downloads" after delays[id] ms, fails, or waits on a gate.
function page({delays={},fail=new Set(),gates={},imported=[]}={}){
 const requests=[],order=[];let inFlight=0,maxInFlight=0;
 const c={Map,Set,Promise,Error,console,VERSION:'1.5.17',location:{protocol:'https:'},
  catalog:{assetRevision:'1.5.17',tests:IDS.map(id=>({id,path:'data/'+id+'.js',title:id}))},
  state:{importedPacks:imported},window:{SHIFT_PACKS:[]},
  Q:new Map(),G:new Map(),loaded:new Set(),loading:new Map(),packDownloads:new Map(),
  officialPacks:new Map(),unavailableCustom:new Set(),archivedIds:new Set(),persistentError:'',showPersistentError(){},
  packLoadMessage:t=>'Could not load the questions for '+t.id+'. Check your connection and try again.',
  registerPack(p,official=false){order.push(p.testId);if(official)c.officialPacks.set(p.testId,p);c.loaded.add(p.testId)},
  document:{createElement:()=>({remove(){}}),head:{append(script){
   const id=/data\/(test-\d+)\.js/.exec(script.src)[1];requests.push(id);inFlight++;maxInFlight=Math.max(maxInFlight,inFlight);
   (async()=>{await sleep(delays[id]??5);if(gates[id])await gates[id];inFlight--;
    if(fail.has(id))return script.onerror();
    c.window.SHIFT_PACKS.push({testId:id});script.onload()})()}}}};
 c.officialEntry=id=>c.catalog.tests.find(t=>t.id===id);
 c.allTests=()=>c.catalog.tests.concat(c.state.importedPacks.map(p=>({id:p.testId})));
 vm.createContext(c);vm.runInContext(loaders,c);
 return {c,requests,order,maxInFlight:()=>maxInFlight,run:name=>vm.runInContext(name,c)};
}
(async()=>{
 {const p=page({delays:Object.fromEntries(IDS.map((id,i)=>[id,90-i*10])),imported:[{testId:'custom-a'}]});
  await p.run('loadAll')();
  a.equal(p.maxInFlight(),9);a.deepEqual(p.requests,IDS);a.deepEqual(p.order,[...IDS,'custom-a']);
  console.log('PASS all missing packs are requested together and register in catalog order, custom packs last');}
 {const p=page({fail:new Set(['test-03','test-07'])});
  await a.rejects(p.run('loadAllOfficial')(),/test-03/);
  a.deepEqual(p.order,IDS.filter(id=>id!=='test-03'&&id!=='test-07'));
  const before=p.requests.length;
  p.c.document.head.append=script=>{const id=/data\/(test-\d+)\.js/.exec(script.src)[1];p.requests.push(id);
   setTimeout(()=>{p.c.window.SHIFT_PACKS.push({testId:id});script.onload()},5)};
  await p.run('loadAllOfficial')();
  a.deepEqual(p.requests.slice(before),['test-03','test-07']);a.equal(new Set(p.order).size,9);
  console.log('PASS a failed pack does not stop the others; the first failure is reported and retry requests only missing packs');}
 {let release;const gate=new Promise(r=>{release=r});
  const p=page({gates:{'test-03':gate}});
  const all=p.run('loadAll')();let done=false;all.then(()=>{done=true});
  await sleep(30);const t=Date.now();await p.run('loadTest')('test-05');
  a(Date.now()-t<200);a(p.order.includes('test-05'));a.equal(done,false);
  release();await all;
  a.equal(p.order.length,9);a.equal(p.requests.filter(x=>x==='test-03').length,1);a.equal(p.requests.filter(x=>x==='test-05').length,1);
  console.log('PASS a stalled pack does not block loading another pack and is not requested twice');}
 {const p=page();
  await Promise.all([p.run('loadAll')(),p.run('loadTest')('test-02'),p.run('loadAllOfficial')(),p.run('loadTest')('test-09')]);
  a.deepEqual([...p.requests].sort(),IDS);a.equal(p.order.length,9);
  console.log('PASS concurrent callers share one request per pack');}
 {const p=page();p.c.window.SHIFT_PACKS.push(...['test-04','test-01','test-09','test-02'].map(testId=>({testId})));
  await p.run('installPackIndexes')();
  a.deepEqual(p.order,['test-01','test-02','test-04','test-09']);a.equal(p.requests.length,0);
  console.log('PASS re-indexing registers already downloaded packs in catalog order');}
 await sleep(20);a.deepEqual(unhandled,[]);
 console.log('PASS no unhandled rejections');
})().catch(e=>{console.error(e);process.exitCode=1});
