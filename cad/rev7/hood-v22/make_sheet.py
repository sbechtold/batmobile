from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
p=Path(__file__).resolve().parent;pr=p.parent/'cosmetic-v21'
f='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
im=Image.new('RGB',(1920,1885),(34,37,42));d=ImageDraw.Draw(im)
def label(x,y,t,sz=28):d.text((x,y),t,font=ImageFont.truetype(f,sz),fill='white')
def tile(path,x,y,w,h):
 a=Image.open(path).convert('RGB');a.thumbnail((w,h),Image.Resampling.LANCZOS);im.paste(a,(x+(w-a.width)//2,y+(h-a.height)//2))
label(20,14,'V22 — hood surface refinement | actual STL renders',32)
tile(pr/'front-quarter.png',10,65,945,600);tile(p/'front-quarter.png',965,65,945,600)
label(20,666,'V21 — previous hood');label(975,666,'V22 — rounded bonnet and fenders')
tile(pr/'top.png',10,715,945,430);tile(p/'top.png',965,715,945,430)
label(20,1148,'V21 — top');label(975,1148,'V22 — top')
tile(p/'hood-quarter.png',10,1190,945,640);tile(p/'front.png',965,1190,945,640)
label(20,1840,'V22 — hood close-up');label(975,1840,'V22 — front')
im.save(p/'shell-v22-preview.jpg',quality=94)
