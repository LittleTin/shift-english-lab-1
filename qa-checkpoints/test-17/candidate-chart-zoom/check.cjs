const vm=require('node:vm'), fs=require('node:fs'), assert=require('node:assert/strict');
const {join}=require('node:path');
const rows=JSON.parse(fs.readFileSync(join(__dirname,'bindings.json')));
if(process.argv.length!==4) throw Error('Usage: node check.cjs <baseline-app.js> <candidate-app.js>');
const mainSrc=fs.readFileSync(process.argv[2],'utf8'),candidateSrc=fs.readFileSync(process.argv[3],'utf8');
function context(src, openCatalog=true){
 let model={events:[],old:null,current:null};
 const st={
  officialEntry:()=>openCatalog, safeMedia:p=>/^assets\/scenes\//.test(p), esc:s=>s,
  t11ScopedChart:()=>false, t12ScopedChart:()=>false, t13ScopedChart:()=>false,
  t14ScopedChart:()=>false, t15ScopedChart:g=>g.id==='t15-g080',
  app:{querySelector:s=>s.endsWith('[open]')?model.old:model.current},
  shell:()=>model.events.push('render'), quizPage:()=>'<main />',
 };
 const start=safeIndex(src,src.includes('const T16_PLUS_REVIEWED_CHARTS')?'const T16_PLUS_REVIEWED_CHARTS':'function officialReviewedChart(');
 const end=safeIndex(src,'const LEGACY_REVIEW_CHARTS');
 vm.createContext(st);vm.runInContext(src.slice(start,end),st);return {st,model};
}
function safeIndex(s,x){let i=s.indexOf(x);assert(i>=0,x);return i}
const mk=([id,testId,part,q,chartWidthPx])=>({id,testId,part,image:'assets/scenes/'+testId+'/'+q+'-graphic.jpg',chartWidthPx,imageAlt:'A neutral, equivalent legend'});
const old=context(mainSrc).st, live=context(candidateSrc), future=live.st, model=live.model;
const nonCatalog=context(candidateSrc,false).st;
for(const row of rows){
 let item=mk(row);
 assert(!old.scopedChartZoom(item,'s'),item.id+' baseline');
 assert(future.scopedChartZoom(item,'s').includes('View full-size chart'),item.id+' patched');
 assert(!nonCatalog.scopedChartZoom(item,'s'),item.id+' must be official');
 for(const [k,bad] of [['id','unknown'],['testId','test-99'],['part',1],['image','assets/scenes/x.jpg'],['chartWidthPx',1199],['imageAlt','  ']])assert(!future.scopedChartZoom({...item,[k]:bad},'s'),item.id+' must reject '+k);
}
const t15={id:'t15-g080',testId:'test-15',part:4,image:'assets/scenes/test-15/q080-graphic.jpg',chartWidthPx:940};
assert.equal(future.scopedChartZoom(t15,'s'),old.scopedChartZoom(t15,'s'));
const node=(key,left,top)=>({dataset:{quizChart:key},open:false,querySelector:()=>({scrollLeft:left,scrollTop:top,scrollTo:o=>model.events.push([o.left,o.top])})});
model.old=node('exam1:t17-g095',52,6);model.current=node('exam1:t17-g095');
future.renderQuizWithChartPosition();assert(model.current.open);assert.deepEqual(model.events.slice(-1),[[52,6]]);
model.current=node('exam1:t17-g089'); future.renderQuizWithChartPosition();assert(!model.current.open);assert.equal(model.events.at(-1),'render');
model.current=node('exam2:t17-g095');future.renderQuizWithChartPosition();assert(!model.current.open);assert.equal(model.events.at(-1),'render');
model.old=null;model.current=node('exam1:t17-g095');future.renderQuizWithChartPosition();assert(!model.current.open);assert.equal(model.events.at(-1),'render');
console.log('6 exact new charts admitted, all altered tokens rejected, T15 reference unchanged.');
console.log('Same-group scroll restored; tab not opened after manual close, group or session change (synthetic).');
