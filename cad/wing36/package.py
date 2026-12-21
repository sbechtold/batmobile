from pathlib import Path
import zipfile,hashlib
D=Path('build/m36');P=Path('print');M=P/'matched23';B=P/'base'
files={'PRINT.md':Path(__file__).with_name('PRINT.md'),'preview.jpg':D/'Batmobile-V36-preview.jpg',
'04-wheels/front-tire-x2.stl':D/'front-tire.stl','04-wheels/rear-tire-x2.stl':D/'tire.stl'}
for path in (P/'hex-b').iterdir():
 folder = {'.stl':'03-hex-drive/', '.step':'CAD/', '.md':'03-hex-drive/'}[path.suffix]
 files[folder+path.name] = path
for p in sorted(D.glob('Batmobile*.stl')):files['01-new/'+p.name]=p

for p in sorted(B.glob('*.stl')):
 if 'tire' not in p.name and 'chassis' not in p.name:files[('05-drive/' if 'front-drive' in p.name else '06-straps/')+p.name]=p
for p in sorted(D.glob('*.step')):
 if p.name!='rim.step':files['CAD/'+p.name]=p
for folder, ext in [('01-new', 'stl'), ('CAD', 'step')]:
 name = f'Batmobile-V36-chassis.{ext}'
 files.pop(f'{folder}/{name}')
 plate = P/'direct-m2'/f'Batmobile-Chassis-M2.{ext}'
 files[f'{folder}/{plate.name}'] = plate
files["angles.jpg"]=D/"Batmobile-V36-angles.jpg"
files["outlines.png"]=D/"Batmobile-V36-outlines.png"
assert len(files)==31,len(files)
out=D/'Batmobile-V36-complete.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for name,path in files.items():z.write(path,name)
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None
 for key,path in files.items():assert z.read(key)==path.read_bytes()
print('Verified',len(files),'files in',out)
