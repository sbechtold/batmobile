from PIL import Image, ImageDraw, ImageFont, ImageOps
from pathlib import Path
P=Path(__file__).parent
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
BG='#e5e9ee'; INK='#172331'; MUT='#506172'; CARD='#d4dbe2'
def font(n,b=False):return ImageFont.truetype(BOLD if b else FONT,n)
def fit(n,w,h,bg=CARD,alpha=False):
 a=Image.open(P/n).convert('RGBA')
 if alpha:a=a.crop(a.getchannel('A').getbbox())
 a=ImageOps.contain(a,(w,h),Image.Resampling.LANCZOS)
 b=Image.new('RGBA',(w,h),bg);b.alpha_composite(a,((w-a.width)//2,(h-a.height)//2))
 return b.convert('RGB')
def t(d,xy,txt,n=23,b=False,c=INK):d.text(xy,txt,font=font(n,b),fill=c)
# Actual photos vs generated geometry. Scale each image to equivalent visible overall car length or width.
w=1600;h=2150;out=Image.new('RGB',(w,h),BG);d=ImageDraw.Draw(out)
t(d,(26,20),'REVISION 3  /  REFERENCE COMPARISON',38,True)
t(d,(28,72),'Original movie-car studio photos and design patent compared with actual subdivision geometry',23,False,MUT)
col=765;xs=[26,809]
for x,label in zip(xs,['ORIGINAL REFERENCE','REBUILT GEOMETRY']):t(d,(x,120),label,26,True)
rows=[('FRONT — MATCHED PERSPECTIVE','photo-front-crop.png','front-perspective.png',442),('FRONT — ORTHOGRAPHIC','orthographic-front.png','front.png',500),('SIDE','photo-side-crop.png','side.png',270),('TOP','orthographic-top.png','top.png',355)]
y=167
for label,reference,model,hh in rows:
 t(d,(26,y),label,23,True);y+=34
 for x,n,alpha,bg in [(xs[0],reference,False,'#ffffff'),(xs[1],model,True,CARD)]:
  out.paste(fit(n,col,hh,bg,alpha),(x,y));d.rectangle((x,y,x+col-1,y+hh-1),outline='#b6c0ca')
 y+=hh+17
t(d,(26,y),'References: Petersen Automotive Museum studio photography; Anton Furst, U.S. design patent D311,882.',18,False,MUT)
t(d,(26,y+27),'First row uses matched perspective; remaining model views are orthographic. LEGO front tire is undersized relative to the original.',18,False,MUT)
out=out.crop((0,0,w,y+64));out.save(P/'batmobile-v3-reference-comparison.png')
# Six actual geometry views; no generated artwork.
W=1500;H=2072;o=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(o)
t(d,(24,20),'1989 BATMOBILE  /  REVISION 3',39,True);t(d,(26,71),'SUBDIVISION SURFACE EXTERIOR REVIEW',23,True,MUT)
def panel(name,x,y,w,h,label,alpha=False):
 if alpha:a=fit(name,w-40,h-72,CARD,True);o.paste(CARD if False else Image.new('RGB',(w,h),CARD),(x,y));o.paste(a,(x+20,y+57))
 else:
  a=ImageOps.fit(Image.open(P/name).convert('RGB'),(w,h),Image.Resampling.LANCZOS);o.paste(a,(x,y))
 d.rounded_rectangle((x+12,y+12,x+12+int(d.textlength(label,font=font(22,True)))+25,y+50),radius=6,fill=INK)
 t(d,(x+24,y+17),label,22,True,'#fff')
 d.rectangle((x,y,x+w-1,y+h-1),outline='#bbc6d1')
panel('three-quarter.png',20,116,1460,730,'FRONT THREE-QUARTER')
panel('side.png',20,860,1460,315,'SIDE',True)
panel('front.png',20,1189,722,355,'FRONT',True)
panel('rear.png',758,1189,722,355,'REAR',True)
panel('rear-three-quarter.png',20,1558,722,445,'REAR THREE-QUARTER')
panel('top.png',758,1558,722,445,'TOP',True)
t(d,(25,2022),'235 mm nominal body target  •  139 mm wheelbase  •  Ø20 mm front / Ø30.25 mm rear LEGO tires',21,False,MUT)
o.save(P/'batmobile-v3-design-review.png')
Image.open(P/'three-quarter.png').convert('RGB').save(P/'batmobile-v3-three-quarter.png')
