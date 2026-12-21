from pathlib import Path
import zipfile,hashlib,json
p=Path(__file__).resolve().parent
with zipfile.ZipFile(p.parent/'cleanup-v10/batmobile-complete-printable-parts-v8.zip') as z:d={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
orig=d.copy();d.pop('FILE-MANIFEST.json')
for a,b in [('batmobile-front-drive-chassis-v8-clean','batmobile-front-drive-chassis-v9-no-sliver'),('front-drive-test-chassis-v8-clean','front-drive-test-chassis-v9-no-sliver')]:
 for ext in ['stl','step']:
  k=next(n for n in d if n.endswith('/'+a+'.'+ext));folder=k.rsplit('/',1)[0]
  if ext=='step':d['06-SOURCE/previous-solid-inputs/'+a+'.step']=d[k]
  del d[k];d[folder+'/'+b+'.'+ext]=(p/(b+'.'+ext)).read_bytes()
 d['START-HERE.md']=d['START-HERE.md'].decode().replace(a,b).encode()
d['START-HERE.md']=('# V9 — final axle-mount sliver cleanup\nOnly the complete chassis and short fit-test chassis have changed from V8. The previous trim stopped 0.15 mm before the top of the axle bearing block, leaving a thin roof strip. The trim has been extended past the top surface; all other parts, including the V8 flange-relief cover, remain byte-identical. Physical printing and fit remain untested. See 05-REFERENCE/v9-sliver-validation.txt and the comparison image. Earlier reference notes show older revisions.\n\n'+d['START-HERE.md'].decode()).encode()
for n,folder,out in [('fix.py','06-SOURCE/rev7/sliver-v11','fix.py'),('preview.py','06-SOURCE/rev7/sliver-v11','preview.py'),('validation.txt','05-REFERENCE','v9-sliver-validation.txt'),('axle-mount-v9-before-after.png','05-REFERENCE','axle-mount-v9-before-after.png')]:
 d[folder+'/'+out]=(p/n).read_bytes()
d['FILE-MANIFEST.json']=json.dumps({n:{'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for n,b in d.items()},indent=2).encode()
dest=p/'batmobile-complete-printable-parts-v9.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for n,b in d.items():z.writestr(n,b)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 manifest=json.loads(z.read('FILE-MANIFEST.json'))
 assert all(hashlib.sha256(z.read(n)).hexdigest()==a['sha256'] for n,a in manifest.items())
 same=[n for n in orig if n.startswith('01-PRINT/') and 'batmobile-front-drive-chassis-v8-clean' not in n];assert all(z.read(n)==orig[n] for n in same)
 print('verified unchanged main parts',len(same),'zip bytes',dest.stat().st_size)
