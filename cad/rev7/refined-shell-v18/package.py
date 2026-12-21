from pathlib import Path
import zipfile,hashlib,json
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).resolve().parent
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',27)
views=[('rear-quarter','Rear three-quarter'),('rear','Rear'),('side','Side mechanical details'),('under','Arched internal cavity')]
W=1000;H=640
canvas=Image.new('RGB',(W*2,H*2+60),'#24262a');d=ImageDraw.Draw(canvas)
d.text((24,15),'V18 — refined exterior and arched cavity',font=font,fill='white')
for j,(v,label) in enumerate(views):
 i=j%2;k=j//2
 im=Image.open(p/f'{v}.png').convert('RGB');im.thumbnail((W,H-40))
 canvas.paste(im,(i*W+(W-im.width)//2,60+k*H+(H-34-im.height)//2))
 d.text((i*W+22,60+k*H+H-34),label,font=font,fill='white')
canvas.save(p/'shell-v18-preview.jpg',quality=92)
with zipfile.ZipFile(p.parent/'continuous-rear-v17/batmobile-complete-printable-parts-v17.zip') as z:d={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
orig=d.copy();del d['FILE-MANIFEST.json']
a='batmobile-body-v17-continuous-rear-drop-on.stl';b='batmobile-body-v18-refined-shell.stl'
del d['01-PRINT/'+a];d['01-PRINT/'+b]=(p/b).read_bytes()
d['START-HERE.md']=('# V18 — refined sculptural shell and smooth barrel cavity\nOnly the shell changed from V17. Internal under-cockpit ribs are replaced with a continuous rectangular opening and elliptical/barrel roof; bore and axle clearance remain downward-facing. The roof thickness is intentionally variable where the simpler cavity requires extra material; use normal slicer infill, not 100% infill. The center deck has a single broad descending crown, thin swept scalloped fins replace the thick fluted wings, and three raised side pipes with integrated couplings plus louvres restore visible mechanical detail. All four insert locations, wheelbase and mechanical parts remain unchanged. The enclosed shape still needs suitable print supports. See the actual STL previews, cross-sections and validation report. Physical fit and print quality have not been tested.\n\n'+d['START-HERE.md'].decode().replace(a,b)).encode()
for name in ['build_v18.py','preview.py','validate.py','seat_relief.py','sections.py','v18-mask.npz','package.py']:
 d['06-SOURCE/rev7/refined-shell-v18/'+name]=(p/name).read_bytes()
for name in ['build.log','validation.txt','shell-v18-preview.jpg','cavity-sections.png','rear.png','rear-quarter.png','side.png','under.png','front-quarter.png']:
 d['05-REFERENCE/v18-'+name]=(p/name).read_bytes()
d['FILE-MANIFEST.json']=json.dumps({n:{'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()} for n,v in d.items()},indent=2).encode()
dest=p/'batmobile-complete-printable-parts-v18.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for k,v in d.items():z.writestr(k,v)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 man=json.loads(z.read('FILE-MANIFEST.json'));assert all(hashlib.sha256(z.read(k)).hexdigest()==v['sha256'] for k,v in man.items())
 same=[k for k in orig if k.startswith('01-PRINT/') and k!='01-PRINT/'+a];assert all(z.read(k)==orig[k] for k in same)
 print('unchanged print parts',len(same),'package bytes',dest.stat().st_size,flush=True)
