from pathlib import Path
import zipfile,hashlib,json
p=Path(__file__).resolve().parent
with zipfile.ZipFile(p.parent/'refined-shell-v18/batmobile-complete-printable-parts-v18.zip') as z:d={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
orig=d.copy();del d['FILE-MANIFEST.json']
a='batmobile-body-v18-refined-shell.stl';b='batmobile-body-v19-swept-fins.stl'
del d['01-PRINT/'+a];d['01-PRINT/'+b]=(p/b).read_bytes()
d['START-HERE.md']=('# V19 — swept fins and matched axle slots\nOnly the shell changed from V18. The front inner wheel-well panels now use a rounded, bottom-open U-shaped axle passage matching the rear design (nominal 7.2 mm slot width, different axle elevations). Rear fins have broader lateral sweep and scalloped trailing edges, with tapered thickness and attached roots. The arched cavity, exterior mechanical details and four insert locations are retained. All other printable parts are unchanged. The shell is one connected watertight mesh; sampled digital assembly and vertical insertion checks found no overlaps with the modeled chassis, tires, axles and hardware. Physical printability and fit still need testing; use supports as required. The fin appearance remains subject to visual approval.\n\n'+d['START-HERE.md'].decode().replace(a,b)).encode()
for name in ['build_v19.py','preview.py','validate.py','seat_relief.py','v19-mask.npz','package.py']:
 d['06-SOURCE/rev7/wing-profile-v19/'+name]=(p/name).read_bytes()
for name in ['build.log','validation.txt','shell-v19-preview.jpg','rear.png','rear-quarter.png','side.png','under.png','front-quarter.png','front-axle.png','rear-axle.png']:
 d['05-REFERENCE/v19-'+name]=(p/name).read_bytes()
d['FILE-MANIFEST.json']=json.dumps({n:{'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()} for n,v in d.items()},indent=2).encode()
dest=p/'batmobile-complete-printable-parts-v19.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for k,v in d.items():z.writestr(k,v)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 man=json.loads(z.read('FILE-MANIFEST.json'));assert all(hashlib.sha256(z.read(k)).hexdigest()==v['sha256'] for k,v in man.items())
 same=[k for k in orig if k.startswith('01-PRINT/') and k!='01-PRINT/'+a];assert all(z.read(k)==orig[k] for k in same)
 print('unchanged print parts',len(same),'package bytes',dest.stat().st_size,flush=True)
