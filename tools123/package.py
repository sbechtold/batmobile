from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from hashlib import sha256
def sha(b):return sha256(b).hexdigest()
o=Path('out123');w=o/'Wheel-options'
for kind in ('STL','Full'):
 name='Batmobile-V123-'+kind+'-Kit'
 with ZipFile(name.replace('123','122')+'.zip') as z:
  d={p.split('/',1)[1]:z.read(p) for p in z.namelist() if not p.endswith('/')}
 check='07 Guides/File checksums.sha256'
 for line in d.pop(check).decode().splitlines():
  h,p=line.split('  ',1)
  assert sha(d[p])==h
 old=d.copy()
 d['01 Body/1x Chassis.stl']=Path('out/V123-chassis.stl').read_bytes()
 d['02 Power/1x Battery hatch.stl']=Path('out/V123-hatch.stl').read_bytes()
 if kind=='Full':
  d['10 Engineering/CAD/Full car assembly.blend']=(o/'V123.blend').read_bytes()
  for n in ['installed','tabs']:d['09 Pictures/Hatch '+n+'.png']=(o/('V123-'+n+'.png')).read_bytes()
  for f in Path('tools123').iterdir():
   if f.is_file():d['10 Engineering/Archive/'+str(f)]=f.read_bytes()
  d['10 Engineering/Source.txt']=b'V123 hatch and chassis in Archive/tools123. Base https://github.com/sbechtold/batmobile/tree/acbb20ebfe73ab348d9937d998c9b4472ed4916f\n'
 p='00 START HERE.txt'
 s=d[p].decode().replace('V122','V123',1)
 d[p]=(s[:s.index('UPGRADING')]+'''UPGRADING FROM V122?
Replace the chassis and hatch together. Fit two M2 inserts to the new chassis.
Keep the existing battery box, hatch screws and all other parts.

'''+s[s.index('FIRST BUILD'):]).encode()
 p='07 Guides/Build guide.txt'
 s=d[p].decode().replace('V122 BUILD','V123 BUILD').replace('V113 chassis','V123 chassis').replace('V113 hatch','V123 hatch')
 d[p]=s.replace('Print the battery box, chassis and hatch as a set.',Path('tools123/README.md').read_text().split('Extract with')[0]).encode()
 assert len([k for k in d if k.endswith('.stl')])==23 and sum(k.endswith('.stl') and old.get(k)==v for k,v in d.items())==21
 assert set(old)<=set(d)
 d[check]=''.join(sha(b)+'  '+p+'\n' for p,b in sorted(d.items())).encode()
 with ZipFile(name+'.zip','w',ZIP_DEFLATED,compresslevel=2) as z:
  for p,b in sorted(d.items()):z.writestr(name+'/'+p,b)
 with ZipFile(name+'.zip') as z:
  assert z.testzip() is None and all(z.read(name+'/'+p)==b for p,b in d.items())
 print(name,len(d),'verified')
