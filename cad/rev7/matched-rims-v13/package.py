from pathlib import Path
import zipfile,hashlib,json
p=Path(__file__).resolve().parent
with zipfile.ZipFile(p.parent/'front-snug-v12/batmobile-complete-printable-parts-v12.zip') as z:d={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
orig=d.copy();del d['FILE-MANIFEST.json']
a='batmobile-rear-petg-rim-cross-front-match';b='batmobile-rear-petg-rim-cross-snug'
for ext,folder in [('stl','01-PRINT'),('step','04-EDITABLE-CAD')]:
 old=d.pop(folder+'/'+a+'.'+ext)
 d[('03-OPTIONAL-PARTS' if ext=='stl' else '04-EDITABLE-CAD')+'/batmobile-rear-petg-rim-cross-original-looser.'+ext]=old
 d[folder+'/'+b+'.'+ext]=(p/(b+'.'+ext)).read_bytes()
d['START-HERE.md']=('# V13 — matched snug rim set\nPrint two front and two rear snug rims in 01-PRINT. Both use identical 4.75 mm overall cross span and 1.85 mm arm width, and the same 0.55 mm span / 0.40 mm arm lead-in enlargement. The front rims are byte-identical to V12; only the rear bore changed. Original tire interfaces, wheel widths, OD, exterior and all other main print parts are unchanged. Optional older rim variants have different bore fits: do not mix if a matching set is desired. Test fit with actual printed axles. Prior notes describe earlier revisions.\n\n'+d['START-HERE.md'].decode().replace(a+'.stl',b+'.stl')).encode()
d['06-SOURCE/rev7/matched-rims-v13/build_rear.py']=(p/'build_rear.py').read_bytes()
d['05-REFERENCE/v13-matched-rims-validation.txt']=(p/'validation.txt').read_bytes()
d['FILE-MANIFEST.json']=json.dumps({n:{'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest()} for n,v in d.items()},indent=2).encode()
dest=p/'batmobile-complete-printable-parts-v13.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for k,v in d.items():z.writestr(k,v)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 man=json.loads(z.read('FILE-MANIFEST.json'));assert all(hashlib.sha256(z.read(k)).hexdigest()==v['sha256'] for k,v in man.items())
 same=[k for k in orig if k.startswith('01-PRINT/') and k!='01-PRINT/'+a+'.stl'];assert all(z.read(k)==orig[k] for k in same)
 print('verified unchanged main parts',len(same),dest.stat().st_size)
# Rim-only matched set including STL and STEP for convenience.
with zipfile.ZipFile(p/'batmobile-matched-snug-rims-v13.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for k in ['01-PRINT/batmobile-front-petg-rim-cross-snug.stl','01-PRINT/'+b+'.stl','04-EDITABLE-CAD/batmobile-front-petg-rim-cross-snug.step','04-EDITABLE-CAD/'+b+'.step']:
  z.writestr(Path(k).name,d[k])
 z.writestr('PRINT-NOTES.txt','Print 2 of each PETG rim. Both cross bores: 4.75 x 1.85 mm nominal. Test physical fit before printing the entire set. Existing tires unchanged.')
with zipfile.ZipFile(p/'batmobile-matched-snug-rims-v13.zip') as z:assert z.testzip() is None
