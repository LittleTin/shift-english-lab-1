// Static CSP regression for the deployed pages. First argument: site root (a checkout of main).
// The real-browser check (HTTP, file://, sync fixture) is still required; this only guards the source.
const a=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=process.argv[2];
const read=f=>fs.readFileSync(path.join(root,f),'utf8');
const PAGES=['index.html','question-debug.html','使用說明.html','語音試聽.html'];
const config=read('assets/shift-sync-config.js'),supabase=/url:\s*'(https:\/\/[^']+)'/.exec(config)?.[1];
a(supabase,'sync config URL not found');
for(const page of PAGES){
 const html=read(page),head=html.slice(0,html.indexOf('</head>'));
 const m=/<meta http-equiv="Content-Security-Policy" content="([^"]+)">/.exec(head);
 a(m,page+': CSP meta missing');
 // The policy must come before any script or stylesheet so it covers them.
 a(head.indexOf(m[0])<Math.min(...['<script','<link rel="stylesheet"','<style'].map(t=>{const i=head.indexOf(t);return i<0?Infinity:i})),page+': CSP meta must precede scripts and styles');
 const d=Object.fromEntries(m[1].split(';').map(x=>x.trim().split(/\s+/)).map(([k,...v])=>[k,v]));
 a.deepEqual(d['script-src'],["'self'"],page+': script-src');
 a.deepEqual(d['object-src'],["'none'"],page+': object-src');
 a.deepEqual(d['base-uri'],["'self'"],page+': base-uri');
 a(!d['script-src'].some(v=>/unsafe/.test(v)),page+': no unsafe script sources');
 if(page==='index.html')a(d['connect-src'].includes(supabase),'index.html connect-src must include '+supabase);
 a(!/<script>|<script\s+(?![^>]*\bsrc=)[^>]*>/.test(html),page+': inline <script> is refused by the policy');
 a(!/\son[a-z]+\s*=\s*["']/i.test(html),page+': inline event handler attributes are refused by the policy');
 a(!/javascript:/i.test(html),page+': javascript: URLs are refused by the policy');
 console.log('PASS '+page+' policy: '+m[1]);
}
for(const f of fs.readdirSync(path.join(root,'assets')).filter(f=>/\.(m?js)$/.test(f))){
 const js=read('assets/'+f);
 a(!/\beval\(|new Function\(|setTimeout\(\s*['"`]|setInterval\(\s*['"`]/.test(js),f+': string evaluation is refused by the policy');
 a(!/[\s'"]on[a-z]+=\\?["']/.test(js),f+': generated inline event handler attributes are refused by the policy');
 a(!/javascript:/i.test(js),f+': javascript: URLs are refused by the policy');
}
console.log('PASS scripts use no eval, generated inline handlers or javascript: URLs');
