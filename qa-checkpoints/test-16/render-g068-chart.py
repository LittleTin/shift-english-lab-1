from hashlib import sha256
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

size=(1200,630)
img=Image.new('RGB',size,'#f5f8fb')
im=ImageDraw.Draw(img)
fontdir=Path('/usr/share/fonts/truetype/dejavu')
f=lambda n,b=False: ImageFont.truetype(str(fontdir/f"DejaVuSans{'-Bold' if b else ''}.ttf"),n)
ink='#102942'
im.rounded_rectangle((30,24,1170,606),radius=22,fill='white',outline='#bac9d5',width=3)
im.text((55,52),'Printed Running Order',font=f(60,True),fill=ink)
xs=[50,265,560,1150]
y=142
h=84
im.rectangle((xs[0],y,xs[-1],y+h),fill=ink)
for ci,value in enumerate(("Number","Performer","Song")):
    anchor, px=('lm', xs[ci]+23) if ci==2 else ('mm',(xs[ci]+xs[ci+1])/2)
    im.text((px,y+h/2),value,font=f(45,True),fill='white',anchor=anchor)
rows=[("1","Ada","Paper Moons"),("2","Ren","The First Snow"),("3","Tom","By the Water"),("4","Bea","Northbound Lights")]
for ri,row in enumerate(rows):
    rowtop=y+h*(ri+1)
    im.rectangle((xs[0],rowtop,xs[-1],rowtop+h),fill='#ffffff' if ri%2==0 else '#f0f5fa',outline='#8198b0',width=3)
    for ci,value in enumerate(row):
        anchor, px=('lm',xs[ci]+23) if ci==2 else ('mm',(xs[ci]+xs[ci+1])/2)
        im.text((px,rowtop+h/2),value,font=f(51),fill=ink,anchor=anchor)
for x in xs[1:-1]:
    im.line((x,y,x,y+5*h),fill='#8198b0',width=3)
path=Path('running-order.jpg')
img.save(path,format='JPEG',quality=87,subsampling=0,optimize=True)
with Image.open(path) as j:
    j.load()
    assert j.size==size and j.mode=='RGB' and j.format=='JPEG'
    j.resize((280,147),Image.Resampling.LANCZOS).save('preview-280.png')
data=path.read_bytes()
print(len(data),sha256(data).hexdigest())
