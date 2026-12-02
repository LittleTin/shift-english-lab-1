from hashlib import sha256
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

size=(1200,700)
canvas=Image.new('RGB',size,'#f6f9fc')
draw=ImageDraw.Draw(canvas)
font_dir=Path('/usr/share/fonts/truetype/dejavu')
font=lambda size,bold=False: ImageFont.truetype(str(font_dir / f"DejaVuSans{'-Bold' if bold else ''}.ttf"),size)
palette={'heading':'#102942','grid':'#8b9eb1','ink':'#102942','bg1':'#ffffff','bg2':'#f0f5fa','inverse':'#ffffff'}
heads=[['Kit'], ['Body depth','(cm)'], ['Insert','included'], ['Refill','port']]
rows=[['Hazel','20','Tall','Top'],['Linden','18','Short','Side'],['Willow','18','Short','Front'],['Birch','20','Short','Front']]
xc=[50,304,629,896,1150]
top=159
hh=139
rh=87
draw.rounded_rectangle((30,28,1170,670),radius=22,fill='#ffffff',outline='#bccbda',width=3)
draw.text((57,57),'Window planter kits',font=font(57,True),fill=palette['heading'])
draw.rectangle((xc[0],top,xc[-1],top+hh),fill=palette['heading'])
for n in range(len(rows)):
    y=top+hh+rh*n
    draw.rectangle((xc[0],y,xc[-1],y+rh),fill=palette['bg1' if not n%2 else 'bg2'],outline=palette['grid'],width=3)
for n,x in enumerate(xc):
    if n not in [0,len(xc)-1]:
        draw.line((x,top,x,top+hh+len(rows)*rh),fill=palette['grid'],width=3)
for i,col in enumerate(heads):
    cx=(xc[i]+xc[i+1])/2
    for dei,s in enumerate(col):
        draw.text((cx,top+hh/2+(dei-(len(col)-1)/2)*49),s,font=font(42,True),fill=palette['inverse'],anchor='mm')
for ri,row in enumerate(rows):
    for ci,s in enumerate(row):
        draw.text(((xc[ci]+xc[ci+1])/2,top+hh+rh*(ri+.5)),s,font=font(48),fill=palette['ink'],anchor='mm')
out=Path('window-planter-kits.jpg')
canvas.save(out,format='JPEG',quality=88,subsampling=0,optimize=True)
with Image.open(out) as im:
    im.load()
    assert im.size==size and im.mode=='RGB' and im.format=='JPEG'
    for w in (280,320):
        im.resize((w,round(w*size[1]/size[0])),Image.Resampling.LANCZOS).save(f'preview-{w}.png')
b=out.read_bytes()
print(out,len(b),sha256(b).hexdigest())
