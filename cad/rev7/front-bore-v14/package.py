from pathlib import Path
import zipfile,hashlib,json
p=Path(__file__).resolve().parent
with zipfile.ZipFile(p.parent/'matched-rims-v13/batmobile-complete-printable-parts-v13.zip') as z:d={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
orig=d.copy();del d['FILE-MANIFEST.json']
renames={'batmobile-front-drive-chassis-v10-contoured-nose':'batmobile-front-drive-chassis-v14-front-bore-5p5','front-drive-test-chassis-v9-no-sliver':'front-drive-test-chassis-v14-front-bore-5p5'}
for a,b in renames.items():
 for ext in ['stl','step']:
  k=next(n for n in d if n.endswith('/'+a+'.'+ext));folder=k.rsplit('/',1)[0]
  if ext=='step':d['06-SOURCE/previous-solid-inputs/'+a+'.step']=d[k]
  del d[k];d[folder+'/'+b+'.'+ext]=(p/(b+'.'+ext)).read_bytes()
 d['START-HERE.md']=d['START-HERE.md'].decode().replace(a,b).encode()
d['START-HERE.md']=('# V14 — front axle running clearance\nThe two circular front bearing holes are enlarged from 5.2 to 5.5 mm nominal (0.15 mm additional radial clearance); axle centers and bore lengths unchanged. Rear bearing holes remain 5.2 mm and all other geometry is unchanged. The matched cross-bore front/rear rims remain exactly the V13 design. Print revised short front drive test chassis before reprinting full chassis; the fit is not physically validated. Earlier references describe prior versions.\n\n'+d['START-HERE.md'].decode()).encode()
d['06-SOURCE/rev7/front-bore-v14/fix_front_bores.py']=(p/'fix_front_bores.py').read_bytes()
d['05-REFERENCE/v14-front-bore-validation.txt']=(p/'validation.txt').read_bytes()
d['FILE-MANIFEST.json']=json.dumps({n:{'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()} for n,v in d.items()},indent=2).encode()
dest=p/'batmobile-complete-printable-parts-v14.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for k,v in d.items():z.writestr(k,v)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 man=json.loads(z.read('FILE-MANIFEST.json'));assert all(hashlib.sha256(z.read(k)).hexdigest()==v['sha256'] for k,v in man.items())
 same=[k for k in orig if k.startswith('01-PRINT/') and Path(k).stem not in renames];assert all(z.read(k)==orig[k] for k in same)
 print('verified unchanged main parts',len(same),dest.stat().st_size)
