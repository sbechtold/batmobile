from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
p=Path.cwd();old=p.parent/'wing-profile-v19'
W,H=980,690
can=Image.new('RGB',(W*2,H*2+58),'#24262a');d=ImageDraw.Draw(can);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
d.text((20,14),'V20 — curved rear wings | actual shell geometry',fill='white',font=f)
for j,(path,caption) in enumerate([(old/'rear.png','V19 — narrow rippled wings'),(p/'rear.png','V20 — broader sculpted wings'),(p/'rear-quarter.png','High rear three-quarter'),(p/'rear-low.png','Low rear three-quarter')]):
 x=j%2*W;y=j//2*H+58
 im=Image.open(path).convert('RGB'); im.thumbnail((W-20,H-45))
 can.paste(im,(x+(W-im.width)//2,y+(H-45-im.height)//2));d.text((x+22,y+H-38),caption,font=f,fill='white')
can.save('shell-v20-preview.jpg',quality=92)
