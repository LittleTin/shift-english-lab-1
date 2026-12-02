(() => {
 const e=document.getElementById('audio-player'), reports=[];
 let previousNotice=false, seenReading=false;
 const key='shift-private-t16-v2-native-visibility';
 function log(type,ev){const timer=document.getElementById('timer');
   reports.push({type,trusted:ev?.isTrusted??null,vis:document.visibilityState,time:Date.now(),media:e.currentTime,paused:e.paused,src:e.currentSrc,rate:e.playbackRate,countdown:timer?.innerText?.trim()??null,modal:document.getElementById('modal')?.open?document.getElementById('modal-content')?.innerText:null});
   if(reports.length>500)reports.shift();
   localStorage.setItem(key,JSON.stringify(reports));}
 document.addEventListener('visibilitychange',x=>log('visibilitychange',x),true);
 for(const t of ['play','pause','seeking','seeked','ratechange','ended'])e.addEventListener(t,x=>log(t,x));
 function observeUi(){
  const title=document.getElementById('formal-expiry-title');
  const notice=!!(title?.textContent.includes('Listening')&&document.getElementById('modal')?.open);
  if(notice&&!previousNotice)log('listening-notice-shown');
  if(!notice&&previousNotice)log('listening-notice-closed');
  previousNotice=notice;
  if(!seenReading&&document.getElementById('main')?.innerText.match(/Part 5 · Q101\b/)){
   seenReading=true;log('reading-q101');
  }
 }
 new MutationObserver(observeUi).observe(document.getElementById('app'),{subtree:true,childList:true,attributes:true,attributeFilter:['open']});
 new MutationObserver(observeUi).observe(document.getElementById('modal'),{subtree:true,childList:true,attributes:true,attributeFilter:['open']});
 setInterval(()=>{if(e.currentSrc)log('sample')},700);log('start');
})();
