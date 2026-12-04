const key='shift-private-t19-final-baseline-v2-native';
function read(){return JSON.parse(localStorage.getItem(key)||'{"schema":2,"droppedSamples":0,"reports":[]}');}
function display(){
 const {schema,droppedSamples,reports}=read(),transitions=reports.filter(x=>x.type!=='sample');
 document.getElementById('show').textContent=JSON.stringify({schema,droppedSamples,trustedHidden:transitions.filter(e=>e.type==='visibilitychange'&&e.trusted&&e.vis==='hidden').length,transitions,recent:reports.slice(-18)},null,2);
}
document.getElementById('download').addEventListener('click',()=>{
 const url=URL.createObjectURL(new Blob([JSON.stringify(read(),null,2)+'\n'],{type:'application/json'}));
 const link=document.createElement('a');link.href=url;link.download='test-19-74b353a5-v2-witness.raw.json';link.click();
 setTimeout(()=>URL.revokeObjectURL(url),1000);
});
setInterval(display,900);display();
