from pathlib import Path
import zipfile,hashlib,json
p=Path(__file__).resolve().parent
with zipfile.ZipFile(p.parent/'sliver-v11/batmobile-complete-printable-parts-v9.zip') as z:d={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
orig=d.copy();d.pop('FILE-MANIFEST.json')
a='batmobile-front-drive-chassis-v9-no-sliver';b='batmobile-front-drive-chassis-v10-contoured-nose'
for ext in ['stl','step']:
 k=next(n for n in d if n.endswith('/'+a+'.'+ext));folder=k.rsplit('/',1)[0]
 if ext=='step':d['06-SOURCE/previous-solid-inputs/'+a+'.step']=d[k]
 del d[k];d[folder+'/'+b+'.'+ext]=(p/(b+'.'+ext)).read_bytes()
d['02-FIT-TESTS/front-nose-fit-test-v10.stl']=(p/'front-nose-fit-test-v10.stl').read_bytes()
d['04-EDITABLE-CAD/front-nose-fit-test-v10.step']=(p/'front-nose-fit-test-v10.step').read_bytes()
d['START-HERE.md']=('# V10 — contoured front nose\nOnly the full chassis print part changed from V9. The center front shelf is recessed to the existing shell underside profile, including a small center tongue behind the turbine. New edge slopes back at the bottom to blend into the existing chassis taper. The cut is confined to the very front, ahead of the axle and gear assembly, and preserves all four M2 fastener positions and surrounding material. The shell and all other parts are unchanged. Print the optional front-nose-fit-test-v10.stl (front 34 mm section with both front screw holes) to check the appearance before committing to a full chassis print. The V9 short drive test remains valid for drivetrain testing. Physical fit not tested. Earlier reference notes show older revisions.\n\n'+d['START-HERE.md'].decode().replace(a,b)).encode()
for n,folder,out in [('fix_nose.py','06-SOURCE/rev7/nose-v12','fix_nose.py'),('preview.py','06-SOURCE/rev7/nose-v12','preview.py'),('validation.txt','05-REFERENCE','v10-nose-validation.txt'),('nose-v10-before-after.png','05-REFERENCE','nose-v10-before-after.png'),('nose-v10-plan-comparison.png','05-REFERENCE','nose-v10-plan-comparison.png'),('after-low.png','05-REFERENCE','nose-v10-low-assembly.png')]:
 d[folder+'/'+out]=(p/n).read_bytes()
d['FILE-MANIFEST.json']=json.dumps({n:{'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for n,b in d.items()},indent=2).encode()
dest=p/'batmobile-complete-printable-parts-v10.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for n,b in d.items():z.writestr(n,b)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 manifest=json.loads(z.read('FILE-MANIFEST.json'));assert all(hashlib.sha256(z.read(n)).hexdigest()==a['sha256'] for n,a in manifest.items())
 same=[n for n in orig if n.startswith('01-PRINT/') and a not in n];assert all(z.read(n)==orig[n] for n in same)
 print('verified unchanged main parts',len(same),'zip bytes',dest.stat().st_size)
