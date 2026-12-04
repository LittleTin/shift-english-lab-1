(() => {
const pre=document.createElement('pre'); pre.hidden=true; pre.id='qa-example-observation';
const log=[]; let previous=null;
function read(reason) {
 if(!pre.isConnected&&document.body) document.body.append(pre);
 const stage=document.querySelector('.formal-stage');
 const box=document.querySelector('.formal-example');
 const img=box?.querySelector('img');
 const a=document.querySelector('audio');
 const form=document.querySelector('.group-questions');
 if(!stage||!box) return;
 const event={reason,mono:performance.now(),media:a.currentTime,src:a.currentSrc,paused:a.paused,visibility:document.visibilityState,stageVisible:!stage.hidden,exampleVisible:!box.hidden&&!stage.hidden,questionVisible:!form?.hidden,imageSrc:img?.currentSrc||img?.src||null,imageLoaded:!!img?.complete&&img.naturalWidth>0,heading:stage.querySelector('h3')?.textContent};
 const key=[event.stageVisible,event.exampleVisible,event.questionVisible,event.imageLoaded,event.heading].join('|');
 if(key!==previous){previous=key;log.push(event);pre.textContent=JSON.stringify(log);}
}
const get=(r)=>()=>read(r);
new MutationObserver(get('dom')).observe(document.documentElement,{subtree:true,childList:true,attributes:true,attributeFilter:['hidden','src']});
document.addEventListener('DOMContentLoaded',get('ready'));
for(const event of ['timeupdate','load','loadeddata']) document.addEventListener(event,get(event),true);
})();
