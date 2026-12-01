const fs=require('node:fs'), assert=require('node:assert/strict'), vm=require('node:vm');
const file=process.argv[2], src=fs.readFileSync(file,'utf8');
const slice=src.slice(src.indexOf('function listeningTimelineSeconds('),src.indexOf('function timerText('));
const test=`
let packReady=false, route='home', doc={hidden:false};
let s={listeningStartedAt:1,listeningRemaining:36.1259375,audioUsed:{g:{status:'interrupted'}}};
const state={active:s};
let f=[{groupId:'prior',duration:3787.7996041666665},{groupId:'g',duration:129.1259375}],g={id:'g'}, cursor=93;
let formalRunning=false,currentAudioGroup=g.id,formalElapsed=0;
const document=doc, performance={now:()=>1};
function questionByActive(){return packReady?{groupId:'g'}:null}
function sessionGroup(id){return id==='g'?g:undefined}
function formalPlan(){return {frames:f,duration:3916.9255416666665}}
function savedGroupElapsed(){return cursor}
function listening(a){return !!a}
`+slice+`
let cold=examSeconds(s); assert.equal(cold,36.1259375);
assert.equal(formalCountdown,null);
packReady=true;route='quiz';syncListeningCountdown(s);
assert.equal(Math.ceil(examSeconds(s)),37);
cursor=97; doc.hidden=true; syncListeningCountdown(s); const hiddenStart=examSeconds(s);
cursor=120; assert.equal(examSeconds(s),hiddenStart);
doc.hidden=false;syncListeningCountdown(s);
assert.equal(examSeconds(s),hiddenStart);
cursor=121;assert.equal(examSeconds(s),hiddenStart-1);
saveListeningCountdown();assert.equal(s.listeningRemaining,hiddenStart-1);
`;
vm.runInNewContext(test,{assert},{filename:file});console.log('PASS cold resume: known persisted clock only, seed on exact loaded media, hidden stable, return no backlog');
