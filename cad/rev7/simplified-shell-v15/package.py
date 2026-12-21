from pathlib import Path
import zipfile,hashlib,json
p=Path(__file__).resolve().parent
with zipfile.ZipFile(p.parent/'front-bore-v14/batmobile-complete-printable-parts-v14.zip') as z:d={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
orig=d.copy();del d['FILE-MANIFEST.json']
a='batmobile-drive-clearance-body-v6.stl';b='batmobile-body-v15-simplified-interior.stl'
del d['01-PRINT/'+a];d['01-PRINT/'+b]=(p/b).read_bytes()
d['START-HERE.md']=('# V15 — simplified body underside\nOnly the body shell changed from V14. The internal low rails have been removed from the main access opening, and the former hollow front/rear fender pockets and narrow side chambers have been filled inside the existing body envelope. Actual wheel arches and tire/axle clearance remain open. All four heat-set insert bores and screw-tip reliefs retain their original nominal dimensions/positions; sampled exported hole areas match the old shell. Nominal drivetrain and battery space are preserved. Geometry was reconstructed at 0.30 mm resolution, so slight exterior tessellation changes are possible; no exterior styling was changed intentionally. The added material is modeled as solid geometry, allowing your slicer to use ordinary infill, not 100% infill. Supports are still required under the main shell roof and other overhangs. Physical fit and support removal have not been tested. Chassis and all other print parts are byte-identical to V14. Earlier notes refer to previous versions.\n\n'+d['START-HERE.md'].decode().replace(a,b)).encode()
for name in ['build_shell.py','preview.py','check_export.py','base.npz','simplified.npz']:
 d['06-SOURCE/rev7/simplified-shell-v15/'+name]=(p/name).read_bytes()
for name in ['shell.npz','outer.npz']:
 d['06-SOURCE/rev4/work/'+name]=(p.parent.parent/'rev4/work'/name).read_bytes()
for name,out in [('validation.txt','v15-shell-validation.txt'),('export-check.txt','v15-export-check.txt'),('shell-v15-before-after.png','shell-v15-before-after.png'),('exterior.png','shell-v15-exterior-assembly.png')]:
 d['05-REFERENCE/'+out]=(p/name).read_bytes()
d['FILE-MANIFEST.json']=json.dumps({n:{'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()} for n,v in d.items()},indent=2).encode()
dest=p/'batmobile-complete-printable-parts-v15.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for k,v in d.items():z.writestr(k,v)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 man=json.loads(z.read('FILE-MANIFEST.json'));assert all(hashlib.sha256(z.read(k)).hexdigest()==v['sha256'] for k,v in man.items())
 same=[k for k in orig if k.startswith('01-PRINT/') and k!='01-PRINT/'+a];assert all(z.read(k)==orig[k] for k in same)
 print('verified unchanged main parts',len(same),dest.stat().st_size)
