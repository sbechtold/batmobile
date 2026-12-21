from pathlib import Path
import zipfile,hashlib,struct,json
P=Path(__file__).resolve().parent;F=P/'out';root=P.parent
old=root/'complete-release/batmobile-complete-printable-parts-v5.zip'
z=F/'batmobile-complete-printable-parts-v6.zip'
replace={'batmobile-drive-clearance-body-v4.stl','batmobile-front-drive-chassis-v5.stl','batmobile-front-drive-chassis-v5.step','front-drive-bearing-keeper.stl','front-drive-bearing-keeper.step','front-axle-bevel-gear-bore-b.stl','front-axle-bevel-gear-bore-b.step','rear-axle-retaining-collar.stl','rear-axle-retaining-collar.step','front-drive-test-chassis.stl','front-drive-test-chassis.step','front-axle-bevel-gear-test.stl','front-axle-bevel-gear-test.step','DRIVETRAIN-TEST-NOTES.md','CHASSIS-V5-INSTRUCTIONS.md','START-HERE.md','FILE-MANIFEST.json'}
files={}
with zipfile.ZipFile(old) as a:
 for n in a.namelist():
  if Path(n).name not in replace:files[n]=a.read(n)
def add(src,dst):files[dst]=src.read_bytes()
for n in ['batmobile-drive-clearance-body-v6','batmobile-front-drive-chassis-v6','front-drive-one-piece-cover-v6','front-axle-bevel-gear-v6-tight','rear-axle-retaining-collar-v6-tight','front-drive-test-chassis-v6','front-axle-bevel-gear-v6-extra-tight','front-axle-bevel-gear-v6-medium','rear-axle-retaining-collar-v6-extra-tight','rear-axle-retaining-collar-v6-medium']:
 folder='02-FIT-TESTS' if 'test-chassis' in n else '03-OPTIONAL-PARTS' if ('extra-tight' in n or 'medium' in n) else '01-PRINT'
 add(F/(n+'.stl'),folder+'/'+n+'.stl')
 if (F/(n+'.step')).exists():add(F/(n+'.step'),'04-EDITABLE-CAD/'+n+'.step')
add(F/'START-HERE-V6.md','START-HERE.md')
for n in ['chassis-v6-assembly-preview.png','chassis-v6-underside-preview.png']:add(F/n,'05-REFERENCE/'+n)
for n in ['hardware.log','gear-check.log','boolean.log']:add(P/n,'05-REFERENCE/v6-'+n+'.txt')
for n in ['build.py','check.py','repair_and_shell.py','shell_boolean.py','hardware_check.py','fit_variants.py','test_chassis.py']:add(P/n,'06-SOURCE/rev7/'+n)
add(root/'rev4/work/shell-front-drive-relief.npz','06-SOURCE/rev4/work/shell-front-drive-relief.npz')
# clear historical reference confusion: old illustrations are only drivetrain reference.
manifest={}
for n,data in files.items():
 if n.endswith('.stl'):
  count=struct.unpack_from('<I',data,80)[0];assert len(data)==84+50*count,n
 manifest[n]={'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as f:
 for n,data in files.items():f.writestr(n,data)
 f.writestr('FILE-MANIFEST.json',json.dumps(manifest,indent=2))
with zipfile.ZipFile(z) as f,zipfile.ZipFile(old) as a:
 assert f.testzip() is None
 for n,m in manifest.items():assert hashlib.sha256(f.read(n)).hexdigest()==m['sha256']
 name='01-PRINT/front-drive-compound-gear-test.stl'
 assert f.read(name)==a.read(name)
 print('compound gear SHA256',manifest[name]['sha256'])
 print(z,len(f.namelist()),'files',sum(n.endswith('.stl') for n in f.namelist()),'STLs',z.stat().st_size,'bytes')
 print('\n'.join(n for n in f.namelist() if n.startswith('01-PRINT/')))
