"""Serve a test candidate on localhost with native single-range Ogg responses."""
import argparse,re
from functools import partial
from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
class Handler(SimpleHTTPRequestHandler):
 extensions_map={**SimpleHTTPRequestHandler.extensions_map,'.ogg':'audio/ogg'}
 def send_head(self):
  self.transfer=None
  header=self.headers.get('Range')
  p=Path(self.translate_path(self.path)).resolve()
  root=Path(self.directory).resolve()
  if not p.is_relative_to(root):
   self.send_error(404)
   return None
  if not header or p.suffix!='.ogg' or not p.is_file():return super().send_head()
  n=p.stat().st_size
  m=re.fullmatch(r'bytes=(\d*)-(\d*)',header.strip())
  if m and (m[1] or m[2]) and n:
   if m[1]:a=int(m[1]);b=min(n-1,int(m[2])) if m[2] else n-1
   else:a=max(0,n-int(m[2]));b=n-1
  else:a,b=1,0
  if not 0<=a<=b<n:
   self.send_response(416);self.send_header('Content-Range',f'bytes */{n}');self.send_header('Content-Length','0');self.end_headers();return None
  f=p.open('rb');f.seek(a)
  self.send_response(206);self.send_header('Accept-Ranges','bytes');self.send_header('Content-Type','audio/ogg')
  self.send_header('Content-Range',f'bytes {a}-{b}/{n}');self.send_header('Content-Length',str(b-a+1));self.end_headers()
  self.transfer=b-a+1
  return f
 def copyfile(self,source,outputfile):
  if self.transfer is None:return super().copyfile(source,outputfile)
  left=self.transfer
  while left:
   data=source.read(min(left,512*1024))
   if not data:break
   outputfile.write(data);left-=len(data)
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--site',type=Path,required=True);p.add_argument('--port',type=int,default=8773);a=p.parse_args()
 site=a.site.resolve()
 if not (site/'data/test-17.json').is_file() or not (site/'index.html').is_file():raise SystemExit('Select a prepared Test 17 candidate.')
 with ThreadingHTTPServer(('127.0.0.1',a.port),partial(Handler,directory=str(site))) as h:
  print(f'Test 17 private local candidate: http://127.0.0.1:{h.server_port}/',flush=True);h.serve_forever()
if __name__=='__main__':main()
