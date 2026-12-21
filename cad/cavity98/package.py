from pathlib import Path
import hashlib,zipfile,tempfile
D=Path('build/m98')
G=Path('cad/cavity98')
sha=lambda x:hashlib.sha256(x).hexdigest()
src=Path('Batmobile-V97-complete.zip')
assert sha(src.read_bytes())=='4718d080b15ff676a9761a03d17540c21f4c897ab4ad632c4fb8aa8da1cd7610'
files={}
with zipfile.ZipFile(src) as z:
 for n in z.namelist():
  if n.startswith(('Mechanics/','CAD/','H2D/','Loose-wheels/')) or n=='DRIVE.md':
   if 'motor-side-retainer' in n:continue
   files[n]=Path('v97')/n
   assert files[n].read_bytes()==z.read(n)
assert len(files)==35
logs=['mesh','clear','fit','exterior','rotation','roll','verify','wheels']
(D/'Checks.txt').write_text(''.join('\n'+n+'\n'+(D/(n+'.log')).read_text() for n in logs))
for n in ['PRINT.md','CLEARANCE.md']:files[n]=G/n
for n in ['Checks.txt','Batmobile-V98-shell.stl','Batmobile-V98-underside.jpg','Batmobile-V98-hood.jpg','Batmobile-V98-assembly.jpg','Batmobile-V98-assembly.blend']:files[n]=D/n
for p in list(G.iterdir())+[Path('cad/snap/build.py')]+[Path('cad/ride97')/(stem+'.py') for stem in ['chassis','roll','rotation','seat']]:
 if p.suffix in ['.sh','.py','.md']:files['Source/'+str(p)]=p
with tempfile.TemporaryDirectory(dir=D) as tmp:
 p=Path(tmp)/'Batmobile-V98-complete.zip'
 hashes={n:sha(f.read_bytes()) for n,f in files.items()}
 with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
  for n,f in sorted(files.items()):z.write(f,n)
  z.writestr('SHA256SUMS.txt',''.join(h+'  '+n+'\n' for n,h in sorted(hashes.items())))
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None and set(z.namelist())==set(files)|{'SHA256SUMS.txt'}
  for n,f in files.items():assert sha(z.read(n))==sha(f.read_bytes())==hashes[n]
 print(len(files)+1,'entries verified',sha(p.read_bytes()))
 p.replace(D/p.name)
