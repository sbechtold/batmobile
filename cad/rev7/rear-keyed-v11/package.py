from pathlib import Path
import zipfile,json,hashlib
p=Path(__file__).resolve().parent
with zipfile.ZipFile(p.parent/'nose-v12/batmobile-complete-printable-parts-v10.zip') as z:d={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
orig=d.copy();d.pop('FILE-MANIFEST.json')
a='batmobile-rear-petg-rim';b=a+'-cross-front-match'
for ext,folder in [('stl','01-PRINT'),('step','04-EDITABLE-CAD')]:
 k=folder+'/'+a+'.'+ext
 d['03-OPTIONAL-PARTS/' + a+'-round-free-spin.stl' if ext=='stl' else '04-EDITABLE-CAD/'+a+'-round-free-spin.step']=d.pop(k)
 d[folder+'/'+b+'.'+ext]=(p/(b+'.'+ext)).read_bytes()
for variant in ['tight','medium']:
 n=a+'-cross-'+variant
 d['03-OPTIONAL-PARTS/'+n+'.stl']=(p/(n+'.stl')).read_bytes()
 d['04-EDITABLE-CAD/'+n+'.step']=(p/(n+'.step')).read_bytes()
# Prior optional keyed duplicates front-matching geometry, remove duplicate print listing.
for k in list(d):
 if k.endswith('/batmobile-rear-petg-rim-keyed-optional.stl') or k.endswith('/batmobile-rear-petg-rim-keyed-optional.step'):del d[k]
d['START-HERE.md']=('# V11 — rear keyed rims\nPrint two rear PETG rims with a + shaped through bore. The front-match variant uses the same 4.95 x 2.05 mm hole as the unchanged front rim. If that fit is loose on your printed axle, use the tight 4.50 x 1.65 mm or medium 4.65 x 1.80 mm optional variant. Choose by testing the actual axle; the nominal printed V3 axle is 4.30 x 1.45 mm. The rim exterior, tire interface, 16 mm width, and 30.25 mm assembled tire OD are unchanged. The keyed rear rims now rotate with the common rear axle, which still turns in the chassis bearings; they no longer turn independently. Original round-bore rear rims are included as an option. All other main print parts are byte-identical to V10. Physical fit has not been verified. Prior notes describe previous configurations.\n\n'+d['START-HERE.md'].decode().replace(a+'.stl',b+'.stl')).encode()
d['06-SOURCE/rev7/rear-keyed-v11/build_rear.py']=(p/'build_rear.py').read_bytes()
d['05-REFERENCE/v11-rear-rim-validation.txt']=(p/'validation.txt').read_bytes()
d['FILE-MANIFEST.json']=json.dumps({n:{'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for n,b in d.items()},indent=2).encode()
dest=p/'batmobile-complete-printable-parts-v11.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for k,v in d.items():z.writestr(k,v)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 man=json.loads(z.read('FILE-MANIFEST.json'));assert all(hashlib.sha256(z.read(k)).hexdigest()==v['sha256'] for k,v in man.items())
 same=[k for k in orig if k.startswith('01-PRINT/') and k!='01-PRINT/'+a+'.stl'];assert all(z.read(k)==orig[k] for k in same)
 print('unchanged main parts',len(same),dest.stat().st_size)
