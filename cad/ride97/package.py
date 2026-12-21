from pathlib import Path
import hashlib,zipfile,tempfile
D=Path('build/m97')
G=Path('cad/ride97')
sha=lambda x:hashlib.sha256(x).hexdigest()
assert sha(Path('Batmobile-V95-complete.zip').read_bytes())=='0eebce67992a475b4a5281064392e6f97419670d2b0e787db49bfa1fc745f0d0'
files={}
with zipfile.ZipFile('Batmobile-V95-complete.zip') as z:
 for n in z.namelist():
  if n.startswith(('Mechanics/','CAD/','H2D/','Loose-wheels/')) or n in ['DRIVE.md','Batmobile-V95-shell.stl']:
   if Path(n).stem in ['chassis','rear-drive-test']:continue
   files[n]=Path('old')/n
   assert files[n].read_bytes()==z.read(n)
assert len(files)==32,len(files)
for folder,ext in [('Mechanics','stl'),('CAD','step')]:
 for key in ['chassis-bed','rear-drive-test','Batmobile-V96-switch-riser']:
  p=(Path('build/m96') if 'riser' in key else D)/(key+'.'+ext)
  files[folder+'/'+p.name]=p
for n in ['PRINT.md','CLEARANCE.md']:files[n]=G/n
for n in ['Checks.txt','Batmobile-V97-profiles.jpg','Batmobile-V97-assembly.jpg','Batmobile-V97-assembly.blend']:files[n]=D/n
for p in G.iterdir():
 if p.suffix in ['.sh','.py'] or p.name=='README.md':files['Source/'+p.name]=p
for n in ['cad/switch96/build.py','cad/snap/build.py']:files['Source/'+n]=Path(n)
with tempfile.TemporaryDirectory(dir=D) as tmp:
 p=Path(tmp)/'Batmobile-V97-complete.zip'
 hashes={n:sha(f.read_bytes()) for n,f in files.items()}
 with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
  for n,f in sorted(files.items()):z.write(f,n)
  z.writestr('SHA256SUMS.txt',''.join(h+'  '+n+'\n' for n,h in sorted(hashes.items())))
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None and set(z.namelist())==set(files)|{'SHA256SUMS.txt'}
  for n,f in files.items():assert sha(z.read(n))==sha(f.read_bytes())==hashes[n]
 print(len(files)+1,'entries verified',sha(p.read_bytes()))
 p.replace(D/p.name)
