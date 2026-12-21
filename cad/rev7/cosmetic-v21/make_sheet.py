from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
p=Path.cwd();old=p.parent/'fin-rebuild-v20'
W,H=980,610
can=Image.new('RGB',(W*2,H*4+58),'#24262a');d=ImageDraw.Draw(can);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
d.text((20,14),'V21 — exterior cosmetic review | actual mesh renders',fill='white',font=f)
views=[(old/'front-quarter.png','V20 — front three-quarter'),(p/'front-quarter.png','V21 — front three-quarter'),(old/'rear.png','V20 — rear'),(p/'rear.png','V21 — rounded fin crowns'),(old/'side.png','V20 — side'),(p/'side.png','V21 — side intake and exposed pipework'),(p/'front.png','V21 — front, scoop and turbine'),(p/'top.png','V21 — top profile')]
for j,(path,caption) in enumerate(views):
 x=j%2*W;y=j//2*H+58
 im=Image.open(path).convert('RGB'); im.thumbnail((W-20,H-45))
 can.paste(im,(x+(W-im.width)//2,y+(H-45-im.height)//2));d.text((x+22,y+H-38),caption,font=f,fill='white')
can.save('shell-v21-preview.jpg',quality=92)
