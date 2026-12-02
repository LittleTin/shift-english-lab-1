(() => {
 const e=document.getElementById('audio-player'), reports=[];
 const key='shift-private-t16-v2-native-visibility';
 function log(type,ev){const timer=document.getElementById('timer');
   reports.push({type,trusted:ev?.isTrusted??null,vis:document.visibilityState,time:Date.now(),media:e.currentTime,paused:e.paused,src:e.currentSrc,rate:e.playbackRate,countdown:timer?.innerText?.trim()??null,modal:document.getElementById('modal')?.open?document.getElementById('modal-content')?.innerText:null});
   if(reports.length>500)reports.shift();
   localStorage.setItem(key,JSON.stringify(reports));}
 document.addEventListener('visibilitychange',x=>log('visibilitychange',x),true);
 for(const t of ['play','pause','seeking','seeked','ratechange','ended'])e.addEventListener(t,x=>log(t,x));
 setInterval(()=>{if(e.currentSrc)log('sample')},700);log('start');
})();
