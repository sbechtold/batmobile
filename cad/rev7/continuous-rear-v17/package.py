from pathlib import Path
import zipfile,hashlib,json
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).resolve().parent
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',27)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
views=[('rear-quarter','Rear three-quarter'),('rear','Rear'),('side','Rear side contour'),('under','Underside / axle slots')]
W=950;H=610
canvas=Image.new('RGB',(W*2,H*len(views)+70),'#23262a');d=ImageDraw.Draw(canvas)
d.text((24,18),'V16 — previous shell',font=font,fill='white');d.text((W+24,18),'V17 — continuous deck and drop-on axle slots',font=font,fill='white')
for j,(v,label) in enumerate(views):
 for i,tag in enumerate(['before','after']):
  im=Image.open(p/f'{tag}-{v}.png').convert('RGB');im.thumbnail((W,H-38))
  canvas.paste(im,(i*W+(W-im.width)//2,70+j*H+(H-32-im.height)//2))
  d.text((i*W+18,70+j*H+H-31),label,font=small,fill='white')
canvas.save(p/'shell-v17-before-after.jpg',quality=91)
with zipfile.ZipFile(p.parent/'smooth-rear-v16/batmobile-complete-printable-parts-v16.zip') as z:d={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
orig=d.copy();del d['FILE-MANIFEST.json']
a='batmobile-body-v16-smooth-rear.stl';b='batmobile-body-v17-continuous-rear-drop-on.stl'
del d['01-PRINT/'+a];d['01-PRINT/'+b]=(p/b).read_bytes()
report=(p/'validation.txt').read_text()
d['START-HERE.md']=('# V17 — continuous rear crown and vertical shell installation\nOnly the shell changed from V16. The scoop-to-afterburner centerline follows one descending rounded surface, and the two vent banks follow the same deck. The rear and front axle clearances are open downward, with rear tire access widened at the hidden lower returns. The wheelbase, axle positions, four threaded insert locations, front profile, rear fins, existing chassis and other printed parts remain unchanged. The 0.30 mm sampled swept-envelope check uses 5.2 mm axle diameter and the nominal wheel track and widths. Actual hardware tolerance varies; no physical fit test was performed. Surface reconstruction retains nominal shell wall thickness with some local variation; inspect in your slicer. Supports still needed for overhangs. See V17 validation for any sampled contacts.\n\n'+d['START-HERE.md'].decode().replace(a,b)).encode()
for name in ['build_v17.py','preview.py','validate.py','seat_relief.py','v17-mask.npz','package.py']:
 d['06-SOURCE/rev7/continuous-rear-v17/'+name]=(p/name).read_bytes()
for name in ['build.log','validation.txt','shell-v17-before-after.jpg','after-rear.png','after-rear-quarter.png','after-side.png','after-under.png']:
 d['05-REFERENCE/v17-'+name]=(p/name).read_bytes()
d['FILE-MANIFEST.json']=json.dumps({n:{'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()} for n,v in d.items()},indent=2).encode()
dest=p/'batmobile-complete-printable-parts-v17.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for k,v in d.items():z.writestr(k,v)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 man=json.loads(z.read('FILE-MANIFEST.json'));assert all(hashlib.sha256(z.read(k)).hexdigest()==v['sha256'] for k,v in man.items())
 same=[k for k in orig if k.startswith('01-PRINT/') and k!='01-PRINT/'+a];assert all(z.read(k)==orig[k] for k in same)
 print('unchanged print parts',len(same),'package bytes',dest.stat().st_size,flush=True)
