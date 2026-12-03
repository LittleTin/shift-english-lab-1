(() => {
 const audio=document.getElementById('audio-player'), reports=[];
 const key='shift-private-t16-74b353a5-native-visibility';
 let previousNotice=false, seenReading=false, frameCount=0, paintSegment=null, paintSegments=[], frameId=null;
 let hiddenDuringNotice=false, droppedSamples=0;
 const dialog=()=>document.getElementById('modal');
 const isListeningNotice=()=>!!(document.getElementById('formal-expiry-title')?.textContent.includes('Listening')&&dialog()?.open);
 function log(type,ev,extra){
  const timer=document.getElementById('timer');
  reports.push({type,trusted:ev?.isTrusted??null,vis:document.visibilityState,time:Date.now(),monoMs:performance.now(),media:audio.currentTime,paused:audio.paused,src:audio.currentSrc,rate:audio.playbackRate,countdown:timer?.innerText?.trim()??null,modal:dialog()?.open?document.getElementById('modal-content')?.innerText:null,...extra});
  if(reports.length>1200){const i=reports.findIndex(x=>x.type==='sample');if(i>=0){reports.splice(i,1);droppedSamples++;}}
  localStorage.setItem(key,JSON.stringify({schema:2,droppedSamples,reports}));
 }
 function startSegment(){
  if(!paintSegment&&!document.hidden)paintSegment={frameCount:0,firstFrameMs:null,lastFrameMs:null};
 }
 function finishSegment(){
  if(!paintSegment)return;
  const {frameCount,firstFrameMs,lastFrameMs}=paintSegment;
  paintSegments.push({frameCount,firstFrameMs,lastFrameMs,spanMs:firstFrameMs===null?null:lastFrameMs-firstFrameMs});
  paintSegment=null;
 }
 document.addEventListener('visibilitychange',ev=>{
  if(previousNotice&&ev.isTrusted){
   if(document.hidden){hiddenDuringNotice=true;finishSegment();}
   else startSegment();
  }
  log('visibilitychange',ev);
 },true);
 for(const t of ['play','pause','seeking','seeked','ratechange','ended'])audio.addEventListener(t,ev=>log(t,ev));
 function frame(ts){
  if(!isListeningNotice())return;
  if(!document.hidden&&paintSegment){
   frameCount++;paintSegment.frameCount++;
   if(paintSegment.frameCount===2)paintSegment.firstFrameMs=ts;
   if(paintSegment.frameCount>=2)paintSegment.lastFrameMs=ts;
  }
  frameId=requestAnimationFrame(frame);
 }
 function observeUi(){
  const notice=isListeningNotice();
  if(notice&&!previousNotice){
   frameCount=0;paintSegment=null;paintSegments=[];hiddenDuringNotice=document.hidden;startSegment();
   log('listening-notice-shown');
   frameId=requestAnimationFrame(frame);
  }
  if(!notice&&previousNotice){
   if(frameId!==null)cancelAnimationFrame(frameId);
   finishSegment();
   const contiguous=hiddenDuringNotice?null:paintSegments[0];
   log('listening-notice-closed',null,{visibleFrameCount:frameCount,firstVisibleFrameMs:contiguous?.firstFrameMs??null,lastVisibleFrameMs:contiguous?.lastFrameMs??null,visibleFrameSpanMs:contiguous?.spanMs??null,visibleFrameSegments:paintSegments,visibleFrameForegroundMs:paintSegments.reduce((ms,x)=>ms+(x.spanMs??0),0),hiddenDuringNotice});
  }
  previousNotice=notice;
  if(!seenReading&&document.getElementById('main')?.innerText.match(/Part 5 · Q101\b/)){
   seenReading=true;log('reading-q101');
  }
 }
 for(const target of [document.getElementById('app'),dialog()])new MutationObserver(observeUi).observe(target,{subtree:true,childList:true,attributes:true,attributeFilter:['open']});
 setInterval(()=>{if(audio.currentSrc&&!seenReading)log('sample')},700);
 log('start',null,{browser:navigator.userAgent,timeOrigin:performance.timeOrigin,page:location.pathname});
})();
