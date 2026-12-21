from pathlib import Path
import zipfile,hashlib,json
p=Path(__file__).resolve().parent
with zipfile.ZipFile(p.parent/'cosmetic-v21/batmobile-complete-printable-parts-v21.zip') as z:d={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
orig=d.copy();del d['FILE-MANIFEST.json']
a='batmobile-body-v21-cosmetic-refinement.stl';b='batmobile-body-v22-refined-hood.stl'
del d['01-PRINT/'+a];d['01-PRINT/'+b]=(p/b).read_bytes()
d['START-HERE.md']=('# V22 — hood only\nThe V21 shell has been reshaped only on the upper bonnet and front fender crowns. Smooth lofted sections give the center a continuous curved contour from the turbine towards the cockpit. The existing mesh topology is retained. All 12 other print parts are byte-identical to V21. No new scale or changes to screw locations, chassis profile, wheel relief, cockpit, rear, fins or pipes. Print shell in the same orientation as V21. Physical fit and finish remain untested. The nominal 2 mm shell is inherited; this localized exterior sculpt is not a certified constant-thickness offset. See validation and actual mesh renders.\n\n'+d['START-HERE.md'].decode().replace(a,b)).encode()
for name in ['reshape.py','preview.py','validate.py','make_sheet.py','package.py']:
 d['06-SOURCE/rev7/hood-v22/'+name]=(p/name).read_bytes()
for name in ['build.log','validation.txt','shell-v22-preview.jpg','front-quarter.png','top.png','hood-quarter.png','front.png']:
 d['05-REFERENCE/v22-'+name]=(p/name).read_bytes()
d['FILE-MANIFEST.json']=json.dumps({n:{'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()} for n,v in d.items()},indent=2).encode()
dest=p/'batmobile-complete-printable-parts-v22.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for k,v in d.items():z.writestr(k,v)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 man=json.loads(z.read('FILE-MANIFEST.json'));assert all(hashlib.sha256(z.read(k)).hexdigest()==v['sha256'] for k,v in man.items())
 same=[k for k in orig if k.startswith('01-PRINT/') and k!='01-PRINT/'+a];assert all(z.read(k)==orig[k] for k in same)
 print('unchanged print parts',len(same),'package bytes',dest.stat().st_size,flush=True)
