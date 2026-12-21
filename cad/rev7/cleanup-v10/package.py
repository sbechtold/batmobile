from pathlib import Path
import zipfile,hashlib,json
p=Path(__file__).resolve().parent
old=p.parent/'drop-in-v9/batmobile-complete-printable-parts-v7.zip'
with zipfile.ZipFile(old) as z:d={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
orig=d.copy();d.pop('FILE-MANIFEST.json')
renames={
'batmobile-front-drive-chassis-v7-drop-in':'batmobile-front-drive-chassis-v8-clean',
'front-drive-test-chassis-v7-drop-in':'front-drive-test-chassis-v8-clean',
'front-drive-one-piece-cover-v7-flat':'front-drive-one-piece-cover-v8-flange-relief'}
for oldname,newname in renames.items():
 for ext in ['stl','step']:
  oldpath=next(n for n in d if n.endswith('/'+oldname+'.'+ext));folder=oldpath.rsplit('/',1)[0]
  # preserve the source CAD used for this revision, clearly not a current printable part
  if ext=='step': d['06-SOURCE/previous-solid-inputs/'+oldname+'.step']=d[oldpath]
  del d[oldpath];d[folder+'/'+newname+'.'+ext]=(p/(newname+'.'+ext)).read_bytes()
for n in ['chassis-v8-clean-preview.png','insert-columns-v8-preview.png','drive-cradle-v8-clearance-preview.png','motor-flange-cover-v8-preview.png','motor-flange-cover-v8-side-preview.png','validation.txt']:
 d['05-REFERENCE/'+('v8-cleanup-validation.txt' if n=='validation.txt' else n)]=(p/n).read_bytes()
for n in ['build_cleanup.py','preview.py']:d['06-SOURCE/rev7/cleanup-v10/'+n]=(p/n).read_bytes()
notes="""# Package V8 — remove legacy lips and add motor flange relief

Three updated printable parts: full chassis, short drive test chassis, and flat cover. The compound drive gear, bicone gear, wheels, collars, shell, motor/battery straps, and other parts are byte-identical to the V7 release.

The negative-Y front axle mount's inner heel is relieved above the floor, leaving the outboard full axle bearing ring and the cover screw supports. All eight motor and battery insert columns remain 8 mm diameter at their original mounting heights. The obsolete cantilever webs outside those columns were removed, excluding intentional saddle and battery pocket structure. Existing insert pockets are unchanged. The four cover screw holes are unchanged.

The cover is still a flat, support-free 3 mm plate, with a 0.55 mm maximum edge trim locally on the motor side, maintaining the entire nominal 4 mm screw-head annulus. A shallow chassis relief clears the retaining flange too. Motor flange OD 14.25 mm, first plastic 2.5 mm from motor face; thickness was not measured, modeled up to 2 mm plus 0.25 mm forward motor displacement. At that condition the local axial cover gap is 0.25 mm. The modeled motor hub diameter is provisional (7 mm). Confirm actual flange thickness and hub clearance with the physical motor. Do not power until it rotates freely by hand.

Print the short drive test chassis first; fit compound gear vertically, add the revised flat cover and four M2x6 screws, then fit the bicone gear/axle and motor. Check flange clearance, gear engagement, and free rotation. Only reprint the full chassis and cover after confirming fit. All CAD and STL files are in the appropriate release folders; older reference images and source contain legacy geometry.
"""
d['05-REFERENCE/V8-CLEANUP-NOTES.md']=notes.encode()
r=d['START-HERE.md'].decode()
for a,b in renames.items():r=r.replace(a,b)
r='# V8 package: cleaned chassis and motor-flange clearance\nRead 05-REFERENCE/V8-CLEANUP-NOTES.md first. This supersedes the V7 chassis and V7 flat cover; only these and the short chassis test changed. Historical notes below describe previous revisions.\n\n'+r
d['START-HERE.md']=r.encode()
d['FILE-MANIFEST.json']=json.dumps({n:{'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()} for n,b in d.items()},indent=2).encode()
dest=p/'batmobile-complete-printable-parts-v8.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for n,b in d.items():z.writestr(n,b)
with zipfile.ZipFile(dest) as z:
 assert z.testzip() is None
 manifest=json.loads(z.read('FILE-MANIFEST.json'))
 assert all(hashlib.sha256(z.read(n)).hexdigest()==a['sha256'] for n,a in manifest.items())
 same=[n for n in orig if n.startswith('01-PRINT/') and Path(n).stem not in renames]
 assert all(z.read(n)==orig[n] for n in same)
 print('verified',len(same),'unchanged main parts;',dest,dest.stat().st_size)
