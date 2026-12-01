#!/usr/bin/env python3
import argparse, hashlib, html, io, json, pathlib
import subprocess, PIL
from PIL import Image, ImageFont
from importlib.metadata import version

HERE = pathlib.Path(__file__).resolve().parent
BASELINE = HERE.parent/'t14-baseline-pinned-435322e/merged/listening.json'
FONT = pathlib.Path('/usr/share/fonts/truetype/dejavu')
FG, WHITE, TINT, EDGE, HEAD = '#172432','#FFFFFF','#F1F5F9','#667786','#23384B'
WIDTH, PAD, HEADY, ROWH = 1440, 40, 210, 110
LAYOUT = {38:([464,361,319,216],['Saturday bird count: four routes']),80:([460,450,450],['Wrapper waste before and after','feed-guide adjustment'])}
sha=lambda data: hashlib.sha256(data).hexdigest()
esc=html.escape

def contrast(a,b):
 def lumin(x):
  x=[int(x[i:i+2],16)/255 for i in (1,3,5)]
  return sum(w*(k/12.92 if k<=0.04045 else ((k+.055)/1.055)**2.4) for w,k in zip([.2126,.7152,.0722],x))
 a,b=sorted([lumin(a),lumin(b)])
 return round((b+.05)/(a+.05),2)

def draw(brief,n):
 widths,title_rows=LAYOUT[n]
 assert sum(widths)==WIDTH-2*PAD
 assert ' '.join(title_rows)==brief['title']
 assert all(len(r)==len(widths) for r in [brief['columns'],*brief['rows']])
 H=HEADY+ROWH*(1+len(brief['rows']))+40
 v=[f'<svg xmlns="http://www.w3.org/2000/svg" xml:lang="en" width="{WIDTH}" height="{H}" viewBox="0 0 {WIDTH} {H}" role="img" aria-labelledby="chart-title chart-desc">',
    f'<title id="chart-title">{esc(brief["title"])}</title>',
    f'<desc id="chart-desc">{esc(brief["alt"])}</desc>',
    f'<desc xml:lang="zh-Hant">{esc(brief["altZh"])}</desc>',
    f'<rect width="{WIDTH}" height="{H}" fill="{WHITE}"/>']
 def line(t,x,y,sz,bold,color,space,align='start'):
  t=str(t)
  fp=FONT/('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')
  assert ImageFont.truetype(str(fp),sz).getlength(t)<=space, (n,t,space)
  weight='bold' if bold else 'normal'
  v.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-size="{sz}" font-weight="{weight}" fill="{color}" text-anchor="{align}">{esc(t)}</text>')
 for i,t in enumerate(title_rows):
  line(t,PAD,80+77*i,66,True,FG,1360)
 for i,r in enumerate([brief['columns'],*brief['rows']]):
  y=HEADY+i*ROWH
  ink=WHITE if i==0 else FG
  fill=HEAD if i==0 else (WHITE if i%2 else TINT)
  v.append(f'<rect x="{PAD}" y="{y}" width="{sum(widths)}" height="{ROWH}" fill="{fill}"/>')
  for col,(w,t) in enumerate(zip(widths,r)):
   left=PAD+sum(widths[:col])
   if col:
    v.append(f'<path d="M{left} {y} v{ROWH}" stroke="{EDGE}" stroke-width="3"/>')
   line(t,left+23 if col==0 else left+w//2,y+74,56 if i==0 else 62,i==0,ink,w-(46 if col==0 else 16),'start' if col==0 else 'middle')
  if i:
   v.append(f'<path d="M{PAD} {y} h{sum(widths)}" stroke="{EDGE}" stroke-width="3"/>')
 v.append(f'<rect x="{PAD}" y="{HEADY}" width="{sum(widths)}" height="{(1+len(brief["rows"]))*ROWH}" fill="none" stroke="{EDGE}" stroke-width="3"/>')
 v.append('</svg>')
 return ('\n'.join(v)+'\n').encode(),H

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--baseline',type=pathlib.Path,default=BASELINE);ap.add_argument('--output',type=pathlib.Path,default=HERE);args=ap.parse_args()
 raw=args.baseline.read_bytes();data=json.loads(raw);groups={x['id']:x for x in data['groups']}
 args.output.mkdir(parents=True,exist_ok=True)
 result={'status':'asset-draft-awaiting-independent-blind-visual-assessment','baseline':'t14-baseline-pinned-435322e/merged/listening.json','baselineSha256':sha(raw),'render':{'scriptSha256':sha(pathlib.Path(__file__).read_bytes()),'Inkscape':subprocess.check_output(["inkscape","--version"],text=True).strip(),'Pillow':PIL.__version__,'fontSha256':{n:sha((FONT/n).read_bytes()) for n in ('DejaVuSans.ttf','DejaVuSans-Bold.ttf')}},'contrastRatios':{'headerText':contrast(WHITE,HEAD),'whiteRowText':contrast(FG,WHITE),'tintedRowText':contrast(FG,TINT)},'groups':{}}
 for n in (38,80):
  k=f't14-g{n:03}';b=groups[k]['graphicBrief'];r,h=draw(b,n)
  image=Image.open(io.BytesIO(subprocess.run(["inkscape","--pipe","--export-type=png","--export-filename=-"],input=r,check=True,capture_output=True).stdout)).convert('RGB')
  assert image.size==(WIDTH,h)
  jpeg=io.BytesIO();image.save(jpeg,format='JPEG',quality=94,subsampling=0,optimize=True,progressive=False)
  files={}
  for ext,blob in [('svg',r),('jpg',jpeg.getvalue())]:
   filename=f'{k}.{ext}';(args.output/filename).write_bytes(blob);files[ext]={'file':filename,'sha256':sha(blob),'bytes':len(blob)}
  result['groups'][k]={'width':WIDTH,'height':h,'graphicBrief':{p:b[p] for p in ('title','titleZh','columns','rows','alt','altZh','requiredBy') if p in b},'files':files,'design':{'titleLines':LAYOUT[n][1],'columnWidthsPx':LAYOUT[n][0],'effectiveTypographyAt390CSSpx':{'title':round(66*390/WIDTH,2),'headers':round(56*390/WIDTH,2),'body':round(62*390/WIDTH,2)},'note':'Neutral header; zebra tint alternates uniformly by row. Row and column order remain exact. No marks, extra computed columns, or conditional styling.'}}
 (args.output/'manifest.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
 print(json.dumps({'manifestSha256':sha((args.output/'manifest.json').read_bytes()),'groups':{k:v['files'] for k,v in result['groups'].items()}},indent=2))

if __name__=='__main__': main()
