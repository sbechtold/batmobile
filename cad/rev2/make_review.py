from PIL import Image, ImageDraw, ImageFont, ImageOps
from pathlib import Path
p=Path(__file__).resolve().parent
W=1500; H=2124
paper='#e4e9ef'; dark='#202833'; line='#c9d0d8'
out=Image.new('RGB',(W,H),paper); d=ImageDraw.Draw(out)
regular='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def txt(x,y,t,size=25,color=dark,weight=False):
    d.text((x,y),t,font=ImageFont.truetype(bold if weight else regular,size),fill=color)
def photo(name,box,label,transparent=False):
    x,y,w,h=box
    a=Image.open(p/(name+'.png')).convert('RGBA')
    if transparent:
        bounds=a.getchannel('A').getbbox()
        a=a.crop(bounds)
        a.thumbnail((w-40,h-90),Image.Resampling.LANCZOS)
        bg=Image.new('RGBA',(w,h),'#d6dce3')
        bg.alpha_composite(a,((w-a.width)//2,(h-a.height)//2+14))
        out.paste(bg.convert('RGB'),(x,y))
    else:
        # Crop the rendered image to the panel while preserving entire vehicle.
        a=ImageOps.fit(a,(w,h),Image.Resampling.LANCZOS,centering=(.5,.5))
        out.paste(a.convert('RGB'),(x,y))
    d.rectangle((x,y,x+w-1,y+h-1),outline=line,width=1)
    d.rounded_rectangle((x+13,y+13,x+13+int(d.textlength(label,font=ImageFont.truetype(bold,22)))+24,y+53),radius=6,fill='#202833')
    txt(x+25,y+20,label,22,'#ffffff',True)
txt(26,24,'1989 BATMOBILE',43,dark,True)
txt(28,77,'REVISION 2   /   EXTERIOR CAD DESIGN REVIEW',22,'#566376',True)
photo('three-quarter',(20,123,1460,740),'FRONT THREE-QUARTER')
photo('side',(20,879,1460,342),'SIDE PROFILE',True)
photo('front',(20,1237,722,375),'FRONT',True)
photo('rear',(758,1237,722,375),'REAR',True)
photo('rear-three-quarter',(20,1628,722,435),'REAR THREE-QUARTER')
photo('top',(758,1628,722,435),'TOP',True)
txt(27,2081,'CAD envelope ≈ 260 × 104 × 52 mm   •   Wheelbase 150 mm   •   Front Ø20 / rear Ø30.25 mm',21,'#48576a')
out.save(p/'batmobile-v2-design-review.png',optimize=True)
# separate hero PNG
Image.open(p/'three-quarter.png').convert('RGB').save(p/'batmobile-v2-three-quarter.png')
