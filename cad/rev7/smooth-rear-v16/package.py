from pathlib import Path
import zipfile,hashlib,json
from PIL import Image,ImageDraw,ImageFont
p=Path(__file__).resolve().parent
# Before/after at same camera angle; actual STL renders, not concept imagery.
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',25)
views=['front-quarter','rear','rear-quarter','top']
W=1000;H=570
canvas=Image.new('RGB',(W*2,H*len(views)+70),'#24262a');d=ImageDraw.Draw(canvas)
d.text((25,20),'V15 — previous shell',font=font,fill='white');d.text((W+25,20),'V16 — refined shell',font=font,fill='white')
for j,v in enumerate(views):
 for i,tag in enumerate(['before','after']):
  im=Image.open(p/f'{tag}-{v}.png').convert('RGB');im.thumbnail((W,H-8))
  canvas.paste(im,(i*W+(W-im.width)//2,70+j*H+(H-im.height)//2))
if not (p/'shell-v16-before-after.jpg').exists(): canvas.save(p/'shell-v16-before-after.jpg',quality=92)
with zipfile.ZipFile(p.parent/'simplified-shell-v15/batmobile-complete-printable-parts-v15.zip') as z:d={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
orig=d.copy();del d['FILE-MANIFEST.json']
a='batmobile-body-v15-simplified-interior.stl';b='batmobile-body-v16-smooth-rear.stl'
del d['01-PRINT/'+a];d['01-PRINT/'+b]=(p/b).read_bytes()
d['START-HERE.md']=('# V16 — smoother exterior and revised rear\nOnly the shell changed from V15. The large exterior surfaces were smoothed in actual mesh geometry, and the rear fin cross-section, vents, circular jet exhaust, smaller exhaust pipes and tail lamps revised. The overall profile, simplified interior and four mounting locations are retained. The shell remains nominally 2 mm away from reinforced features; smoothing can locally change wall thickness. The original mechanical parts are unchanged. The export is one closed manifold region and the 0.30 mm sampled assembly comparison confirms no intersection with either tire or front drive parts; a small 0.351 mm³ sampled contact at the chassis seam remains within one 0.30 mm grid layer. Inspect the seam and trim if necessary. A localized 0.20 mm seating relief tapers out at the four mounting feet and at the lower seam contact band. Insert hole cross-sectional area is slightly reduced by the reconstruction; check the hot insert fit and ream if needed before installation. The fins and roof still require appropriate support; no physical print or fit test was performed. STL is high resolution, so it is larger than prior versions.\n\n'+d['START-HERE.md'].decode().replace(a,b)).encode()
for name in ['build_v16.py','smooth_final.py','preview.py','preview_final.py','validate.py','seat_relief.py','seam_relief.py','v16-mask.npz','package.py']:
 d['06-SOURCE/rev7/smooth-rear-v16/'+name]=(p/name).read_bytes()
for name in ['voxel_shell.py','work/components.json']+['work/components/core%03d.stl'%i for i in [0,1,8,9]]:
 d['06-SOURCE/rev4/'+name]=(p.parent.parent/'rev4'/name).read_bytes()
for name in ['build.log','validation.txt','shell-v16-before-after.jpg','after-rear.png','after-front-quarter.png','after-rear-quarter.png','after-top.png']:
 d['05-REFERENCE/v16-'+name]=(p/name).read_bytes()
d['FILE-MANIFEST.json']=json.dumps({n:{'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()} for n,v in d.items()},indent=2).encode()
dest=p/'batmobile-complete-printable-parts-v16.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for k,v in d.items():z.writestr(k,v)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 man=json.loads(z.read('FILE-MANIFEST.json'));assert all(hashlib.sha256(z.read(k)).hexdigest()==v['sha256'] for k,v in man.items())
 same=[k for k in orig if k.startswith('01-PRINT/') and k!='01-PRINT/'+a];assert all(z.read(k)==orig[k] for k in same)
 print('unchanged print parts',len(same),'package bytes',dest.stat().st_size,flush=True)
