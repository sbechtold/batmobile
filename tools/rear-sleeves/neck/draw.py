from PIL import Image,ImageDraw,ImageFont
import math
from pathlib import Path
p=Path(__file__).resolve().parent
im=Image.new('RGB',(1800,1080),'#eef4f7');d=ImageDraw.Draw(im)
ink='#132e43';teal='#00695f';orange='#ab4305'
def label(x,y,t,sz,c=ink,b=False):
 d.text((x,y),t,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',sz),fill=c,anchor='lm')
label(54,68,'Rear axle    /    M2×6 through the narrow sleeve',49,ink,True)
label(1510,69,'TRIAL  C',36,teal,True)
for i,t in enumerate(['Installed beside the bearing','Bare sleeve and flat shoulder']):
 x=900*i
 label(x+54,157,t,34,teal,True)
 a=Image.open(p/f'render{i}.png').resize((900,339),Image.Resampling.LANCZOS);im.paste(a,(x,203),a)
d.rectangle((0,542,1800,1080),fill='white')
label(52,605,'Section through the screw',33,ink,True)
X=245;Y=846;k=55
def pt(x,y):return (X+k*x,Y-k*y)
def poly(points,color):d.polygon([pt(*v) for v in points],fill=color)
r=k*2.975;d.ellipse((X-r,Y-r,X+r,Y+r),fill='#10a793')
for a,c in [(4.3,'white'),(4,'#58718b')]:
 poly([(a/math.sqrt(3)*math.cos(i*math.pi/3),a/math.sqrt(3)*math.sin(i*math.pi/3)) for i in range(6)],c)
poly([(-2.04,3),(2.04,3),(2.04,2.75),(1.09,1.8),(1.09,-3),(-1.09,-3),(-1.09,1.8),(-2.04,2.75)],'white')
poly([(-2,2.75),(2,2.75),(1,1.75),(1,-3.25),(-1,-3.25),(-1,1.75)],'#f5842b')
for x,y,s,t,c in [(350,698,'Ø4 mm head','90° countersink',orange),(310,850,'Printed axle','Ø1.65 mm pilot',ink),(300,1023,'Tip projects','0.25–0.30 mm',orange)]:
 d.line((x,y,455,y),fill=c,width=3);label(475,y-20,s,30,c,True);label(475,y+20,t,29)
d.rounded_rectangle((870,584,1750,1038),24,fill='#eaf4f2')
label(919,650,'0.09 mm radial margin',46,teal,True)
for i,t in enumerate(['Both sides • 360° rotation • 0.30 mm travel','Screw center sits 2.20 mm outboard of the','flat bearing shoulder. Bearings stay put.','Check the actual fit by hand before power.','Print the new axle and two matching sleeves.']):
 label(919,[719,801,844,932,977][i],t,31,ink if i<3 else orange)
im.save(p/'Through-Screw-C.png')
