from pathlib import Path
import zipfile,hashlib,json
p=Path(__file__).resolve().parent
with zipfile.ZipFile(p.parent/'wing-profile-v19/batmobile-complete-printable-parts-v19.zip') as z:d={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
orig=d.copy();del d['FILE-MANIFEST.json']
a='batmobile-body-v19-swept-fins.stl';b='batmobile-body-v20-sculpted-fins.stl'
del d['01-PRINT/'+a];d['01-PRINT/'+b]=(p/b).read_bytes()
d['START-HERE.md']=('# V20 — sculpted rear fins\nThe shell fin geometry was rebuilt after inspecting the Mecum gallery of the licensed exhibition vehicle at https://www.mecum.com/lots/1144589/1989-batmobile/ (rear and rear three-quarter photos). The new design uses broad swept webs with four curved ridges, rather than the earlier narrow corrugated fins. The V19 axle slots and mechanical components are retained. Physical fit and print quality remain untested; review the actual geometry previews before committing to a full shell print.\n\n'+d['START-HERE.md'].decode().replace(a,b)).encode()
for name in ['build_v20.py','preview.py','validate.py','seat_relief.py','v20-mask.npz','make_sheet.py','package.py']:
 d['06-SOURCE/rev7/fin-rebuild-v20/'+name]=(p/name).read_bytes()
for name in ['build.log','validation.txt','shell-v20-preview.jpg','rear.png','rear-quarter.png','side.png','under.png','front-quarter.png','front-axle.png','rear-axle.png','rear-low.png']:
 d['05-REFERENCE/v20-'+name]=(p/name).read_bytes()
d['FILE-MANIFEST.json']=json.dumps({n:{'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()} for n,v in d.items()},indent=2).encode()
dest=p/'batmobile-complete-printable-parts-v20.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for k,v in d.items():z.writestr(k,v)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 man=json.loads(z.read('FILE-MANIFEST.json'));assert all(hashlib.sha256(z.read(k)).hexdigest()==v['sha256'] for k,v in man.items())
 same=[k for k in orig if k.startswith('01-PRINT/') and k!='01-PRINT/'+a];assert all(z.read(k)==orig[k] for k in same)
 print('unchanged print parts',len(same),'package bytes',dest.stat().st_size,flush=True)
