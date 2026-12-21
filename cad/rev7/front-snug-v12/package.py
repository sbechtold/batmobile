from pathlib import Path
import zipfile,hashlib,json
p=Path(__file__).resolve().parent
with zipfile.ZipFile(p.parent/'rear-keyed-v11/batmobile-complete-printable-parts-v11.zip') as z:d={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
orig=d.copy();del d['FILE-MANIFEST.json']
a='batmobile-front-petg-rim';b=a+'-cross-snug'
for ext,folder in [('stl','01-PRINT'),('step','04-EDITABLE-CAD')]:
 old=d.pop(folder+'/'+a+'.'+ext)
 d[('03-OPTIONAL-PARTS' if ext=='stl' else '04-EDITABLE-CAD')+'/'+a+'-original-looser.'+ext]=old
 d[folder+'/'+b+'.'+ext]=(p/(b+'.'+ext)).read_bytes()
 n=a+'-cross-light-snug'
 d[('03-OPTIONAL-PARTS' if ext=='stl' else '04-EDITABLE-CAD')+'/'+n+'.'+ext]=(p/(n+'.'+ext)).read_bytes()
d['START-HERE.md']=('# V12 — snug front rim bore\nFront rim cross bore reduced from 4.95 x 2.05 mm to 4.75 x 1.85 mm (0.10 mm reduction per opposing surface). Print one and test with actual axle. If too tight, use optional light-snug 4.85 x 1.95 mm. External geometry, 12 mm width, TPU snap fit and 20 mm assembled OD are unchanged. Rear rims are unchanged from V11; rear front-match name refers to the original front bore, not V12. All other main print files unchanged. Physical friction fit not verified. Historical notes below describe earlier revisions.\n\n'+d['START-HERE.md'].decode().replace(a+'.stl',b+'.stl')).encode()
d['06-SOURCE/rev7/front-snug-v12/build_front.py']=(p/'build_front.py').read_bytes()
d['05-REFERENCE/v12-front-rim-validation.txt']=(p/'validation.txt').read_bytes()
d['FILE-MANIFEST.json']=json.dumps({n:{'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()} for n,v in d.items()},indent=2).encode()
dest=p/'batmobile-complete-printable-parts-v12.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for k,v in d.items():z.writestr(k,v)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 man=json.loads(z.read('FILE-MANIFEST.json'));assert all(hashlib.sha256(z.read(k)).hexdigest()==v['sha256'] for k,v in man.items())
 same=[k for k in orig if k.startswith('01-PRINT/') and k!='01-PRINT/'+a+'.stl'];assert all(z.read(k)==orig[k] for k in same)
 print('verified unchanged main parts',len(same),dest.stat().st_size)
