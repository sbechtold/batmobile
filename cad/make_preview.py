from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
p=Path('output')
a=Image.open(p/'_assembled.png').convert('RGB')
b=Image.open(p/'_exploded.png').convert('RGB')
W=1200; H=1630
out=Image.new('RGB',(W,H),'#131a23')
d=ImageDraw.Draw(out)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
d.text((32,25),'1989-STYLE TURBINE CAR',font=ImageFont.truetype(bold,35),fill='#f5f7fb')
d.text((32,70),'260 mm length  •  150 mm wheelbase  •  LEGO wheel envelopes',font=ImageFont.truetype(font,21),fill='#b8c4d5')
out.paste(a,(0,108));d.rectangle((20,126,210,169),fill='#131a23');d.text((32,134),'ASSEMBLED',font=ImageFont.truetype(bold,20),fill='white')
out.paste(b,(0,843));d.rectangle((20,861,245,904),fill='#131a23');d.text((32,869),'EXPLODED VIEW',font=ImageFont.truetype(bold,20),fill='white')
d.text((32,1580),'Graphite shell  •  Gray chassis  •  Amber removable motor tray',font=ImageFont.truetype(font,21),fill='#cbd5e1')
out.save(p/'batmobile-assembly-preview.png')
