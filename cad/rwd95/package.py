from pathlib import Path
import hashlib,zipfile,tempfile
D=Path('build/m95')
G=Path('cad/rwd95')
files={}
def add(name,p):
 assert name not in files
 files[name]=Path(p)
for name in ['PRINT.md','DRIVE.md','CLEARANCE.md']: add(name,G/name)
for n in ['assembly.blend','assembly.jpg','details.jpg','shell.stl']:
 name='Batmobile-V95-'+n
 add(name,D/name)
for p in Path('print/h2d').iterdir():
 if p.name in ['Aligned-STLs.zip','All-4-Wheels.3mf','Front-26mm.3mf','Rear-30.25mm.3mf','plate.jpg','PRINT.md']:add('H2D/'+p.name,p)
for n in ['chassis','front-axle-76-x1','rear-axle-86-x1','compound-10T','rear-drive-test','snap/compound-cover-x1','split/bearing-cap-x4','wide10/bi-cone-wide-18T','hex-b/rim-x4','base/battery-screw-down-strap','base/motor-screw-down-strap','base/motor-side-retainer','m30/front-tire','m29/tire']:
 tag=n.split('/')[-1]
 folder='Loose-wheels' if n.startswith(('hex-b','m30','m29')) else 'Mechanics'
 if tag=='tire':tag='rear-tire'
 for ext in ['step','stl']:
  src=D/n if '/' not in n else Path('build' if n.startswith(('m29','m30')) else 'print')/n
  if ext=='step' and n.startswith('base/'):src=Path('cad/rev6/out')/tag
  add(('CAD' if ext=='step' else folder)+'/'+tag+'.'+ext,str(src)+'.'+ext)
assert len(files)==41
for p in G.iterdir():
 if p.suffix in ['.py','.sh']:add('Source/'+p.name,p)
add('Source/README.md',G/'README.md')
add('Checks.txt','evidence/v95-rwd.txt')
def sha(data):return hashlib.sha256(data).hexdigest()
with tempfile.TemporaryDirectory(dir=D) as temp:
 path=Path(temp)/'Batmobile-V95-complete.zip'
 sums={n:sha(p.read_bytes()) for n,p in files.items()}
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=4) as z:
  for n,p in sorted(files.items()):z.write(p,n)
  z.writestr('SHA256SUMS.txt',''.join(h+'  '+n+'\n' for n,h in sorted(sums.items())))
 with zipfile.ZipFile(path) as z:
  assert z.testzip() is None and set(z.namelist())==set(files)|{'SHA256SUMS.txt'}
  for n,p in files.items():assert sha(z.read(n))==sha(p.read_bytes())==sums[n]
 print(len(files)+1,'entries verified',sha(path.read_bytes()))
 path.replace(D/path.name)
