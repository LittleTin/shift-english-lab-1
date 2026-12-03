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
   await loadTest('test-18');
   const q=officialPacks.get('test-18')?.questions?.slice().sort((a,b)=>a.number-b.number);
   if(q?.length!==200 || q.find(x=>x.id==='t18-q098')?.groupId!=='t18-g098')throw new Error('Unexpected pinned candidate');
   await startSession(q,'Check the Clue, Keep the Plan · QA final listening','exam','t18-q098');
   status.textContent='Select Start Formal Listening. This test will play G098 from its start; do not seek or change speed.';
  }catch(e){status.textContent=String(e);button.disabled=false}
 });
})();
