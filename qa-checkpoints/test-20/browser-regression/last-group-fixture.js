/* QA-only launcher: select the final listening group at initial session creation. */
(() => {
 const button=document.getElementById('qa-start-last');
 const status=document.getElementById('qa-last-status');
 button.addEventListener('click',async()=>{
  if(syncOwner || diagnostic || route!=='home'){
   status.textContent='Use a fresh private Chrome tab at this local address, without signing in.';
   return;
  }
  button.disabled=true;
  try{
   await loadTest('test-20');
   const q=officialPacks.get('test-20')?.questions?.slice().sort((a,b)=>a.number-b.number);
   if(q?.length!==200 || q.find(x=>x.id==='t20-q098')?.groupId!=='t20-g098')throw new Error('Unexpected pinned candidate');
   await startSession(q,'The Choices Behind the Words · QA final listening','exam','t20-q098');
   status.textContent='Select Start Formal Listening. This test will play G098 from its start; do not seek or change speed.';
  }catch(e){status.textContent=String(e);button.disabled=false}
 });
})();
