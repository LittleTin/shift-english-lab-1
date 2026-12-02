from hashlib import sha256
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
size=(1200,580)
img=Image.new('RGB',size,'#f5f8fb')
d=ImageDraw.Draw(img)
fontdir=Path('/usr/share/fonts/truetype/dejavu')
f=lambda n,b=False: ImageFont.truetype(str(fontdir/f"DejaVuSans{'-Bold' if b else ''}.ttf"),n)
ink='#102942'
d.rounded_rectangle((30,25,1170,552),radius=22,fill='white',outline='#bac9d5',width=3)
d.text((56,51),'Depot Hall Connections',font=f(59,True),fill=ink)
d.text((58,119),'Does this room connect directly to this hall?',font=f(40),fill=ink)
xs=[52,348,615,882,1148]; y=181; h=86
d.rectangle((xs[0],y,xs[-1],y+h),fill=ink)
for ci,value in enumerate(("Room","West Hall","East Hall","North Hall")):
    d.text(((xs[ci]+xs[ci+1])/2,y+h/2),value,font=f(43,True),fill='white',anchor='mm')
rows=[('Returns','Yes','Yes','No'),('Inspection','Yes','Yes','Yes'),('Storage','No','Yes','Yes')]
for ri,row in enumerate(rows):
    yy=y+h*(ri+1)
    d.rectangle((xs[0],yy,xs[-1],yy+h),fill='#ffffff' if ri%2==0 else '#f0f5fa',outline='#8198b0',width=3)
    for ci,value in enumerate(row):
        d.text(((xs[ci]+xs[ci+1])/2,yy+h/2),value,font=f(50),fill=ink,anchor='mm')
for x in xs[1:-1]:
    d.line((x,y,x,y+4*h),fill='#8198b0',width=3)
p=Path('depot-hall-connections.jpg')
img.save(p,format='JPEG',quality=88,subsampling=0,optimize=True)
with Image.open(p) as j:
    j.load()
    assert j.size==size and j.mode=='RGB' and j.format=='JPEG'
    j.resize((280,135),Image.Resampling.LANCZOS).save('preview-280.png')
b=p.read_bytes()
print(len(b),sha256(b).hexdigest())
