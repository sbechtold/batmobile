from pathlib import Path
import zipfile,hashlib,json
p=Path(__file__).resolve().parent
with zipfile.ZipFile(p.parent/'fin-rebuild-v20/batmobile-complete-printable-parts-v20.zip') as z:d={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
orig=d.copy();del d['FILE-MANIFEST.json']
a='batmobile-body-v20-sculpted-fins.stl';b='batmobile-body-v21-cosmetic-refinement.stl'
del d['01-PRINT/'+a];d['01-PRINT/'+b]=(p/b).read_bytes()
d['START-HERE.md']=('# V21 — exterior cosmetic pass\nReference: the Mecum gallery of the licensed exhibition vehicle at https://www.mecum.com/lots/1144589/1989-batmobile/ (front, side and rear photographs). Rounded fin crowns, smoothed hood panels, shallow side inlet recess, varied pipe diameters and coupling features, a refined roof scoop and center windshield divider. No through-hole was created in the side or scoop. Existing mounting datum, wheel and axle relief and drivetrain are retained. Four insert positions unchanged; all 12 other print parts byte-identical. Physical fit and print quality remain untested. See actual geometry renders and validation report.\n\n'+d['START-HERE.md'].decode().replace(a,b)).encode()
for name in ['build_v21.py','preview.py','validate.py','seat_relief.py','v21-mask.npz','make_sheet.py','protected_compare.py','skin_guard.py','hood_reshape.py','package.py']:
 d['06-SOURCE/rev7/cosmetic-v21/'+name]=(p/name).read_bytes()
for name in ['build.log','validation.txt','shell-v21-preview.jpg','rear.png','rear-quarter.png','side.png','under.png','front-quarter.png','front-axle.png','rear-axle.png','rear-low.png','front.png','top.png','side-detail.png','protected-comparison.txt','skin-guard.log','hood-reshape.log']:
 d['05-REFERENCE/v21-'+name]=(p/name).read_bytes()
d['FILE-MANIFEST.json']=json.dumps({n:{'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()} for n,v in d.items()},indent=2).encode()
dest=p/'batmobile-complete-printable-parts-v21.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for k,v in d.items():z.writestr(k,v)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 man=json.loads(z.read('FILE-MANIFEST.json'));assert all(hashlib.sha256(z.read(k)).hexdigest()==v['sha256'] for k,v in man.items())
 same=[k for k in orig if k.startswith('01-PRINT/') and k!='01-PRINT/'+a];assert all(z.read(k)==orig[k] for k in same)
 print('unchanged print parts',len(same),'package bytes',dest.stat().st_size,flush=True)
