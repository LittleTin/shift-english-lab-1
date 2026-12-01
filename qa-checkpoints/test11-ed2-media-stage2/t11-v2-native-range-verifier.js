const a=window.expectOpus, report=document.querySelector('#report')
const out={whole200:0,edge206:0,verifiedExactSha256:0,verifiedExactEdgeBytes:0,errors:[],done:false,browser:navigator.userAgent}
const hash=async b=>[...new Uint8Array(await crypto.subtle.digest('SHA-256',b))].map(n=>n.toString(16).padStart(2,'0')).join('')
const show=()=>report.textContent=JSON.stringify(out,null,2)
async function one(x){
  try {
    const r=await fetch('/'+x.path,{cache:'no-store'}), b=new Uint8Array(await r.arrayBuffer())
    if(r.status!==200||r.headers.get('Content-Type')?.split(';')[0]!=='audio/ogg'||r.headers.get('Accept-Ranges')!=='bytes'||b.length!==x.bytes)throw Error('200 length/MIME/range support')
    out.whole200++
    if(await hash(b)!==x.sha256)throw Error('whole SHA differs')
    out.verifiedExactSha256++
    for(const i of [0,b.length-32]){
      const z=await fetch('/'+x.path,{cache:'no-store',headers:{Range:'bytes='+i+'-'+(i+31)}}),p=new Uint8Array(await z.arrayBuffer())
      if(z.status!==206||z.headers.get('Content-Range')!==`bytes ${i}-${i+31}/${x.bytes}`||p.length!==32)throw Error('206 length or header at '+i)
      out.edge206++
      if(!p.every((n,j)=>n===b[i+j]))throw Error('wrong bytes at '+i)
      out.verifiedExactEdgeBytes++
    }
  } catch(e){out.errors.push([x.path,e.message])}
}
document.querySelector('#run').onclick=async e=>{
 e.target.disabled=true;show();
 for(let i=0;i<a.length;i+=8){await Promise.all(a.slice(i,i+8).map(one));show()}
 out.done=true;show()
}
