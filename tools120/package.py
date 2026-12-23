from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from hashlib import sha256
def sha(b):return sha256(b).hexdigest()
o=Path('out120');w=o/'Wheel-options'
for kind in ('STL','Full'):
 name='Batmobile-V120-'+kind+'-Kit'
 with ZipFile(name.replace('120','118')+'.zip') as z:
  d={p.split('/',1)[1]:z.read(p) for p in z.namelist() if not p.endswith('/')}
 check='07 Guides/File checksums.sha256'
 for line in d.pop(check).decode().splitlines():
  h,p=line.split('  ',1)
  assert sha(d[p])==h
 old=d.copy()
 for side,label in [('front','Front tire 26mm TPU'),('rear','Rear tire 30.25mm TPU')]:
  d['05 Wheels/A - Snap on/2x '+label+'.stl']=(o/('V120-'+side+'-snap.stl')).read_bytes()
  if kind=='Full':d['10 Engineering/CAD/'+label+'.step']=(o/(side+'-tire.step')).read_bytes()
 with ZipFile(w/'Aligned-STLs.zip') as z:
  for folder,label,src in [('1x Full set','Full set','All-4-Wheels'),('2x Front 26mm','Front 26mm','Front-26mm'),('2x Rear 30.25mm','Rear 30.25mm','Rear-30.25mm')]:
   prefix='05 Wheels/B - Print together/'+folder+'/'+label+' '
   assert d[prefix+'Rim-PETG.stl']==z.read(src+'/Rim-PETG.stl')
   d[prefix+'Tire-TPU.stl']=z.read(src+'/Tire-TPU.stl')
   if kind=='Full':d['08 H2D/Wheels - choose one layout/'+folder+'.3mf']=(w/(src+'.3mf')).read_bytes()
 if kind=='Full':
  d['10 Engineering/CAD/Full car assembly.blend']=(o/'V120.blend').read_bytes()
  del d['09 Pictures/Rim comparison - new on right.png']
  for n in ['wheels','tread']:d['09 Pictures/'+n+'.png']=(o/('V120-'+n+'.png')).read_bytes()
  for f in Path('tools120').iterdir():
   if f.is_file():d['10 Engineering/Archive/'+str(f)]=f.read_bytes()
  d['10 Engineering/Source.txt']=b'V120 tire tools in Archive/tools120. Base https://github.com/sbechtold/batmobile/tree/06459b77fc40cf86407c9f20c70f6117388f5b7b\n'
 p='00 START HERE.txt'
 s=d[p].decode().replace('V118','V120',1)
 d[p]=(s[:s.index('UPGRADING')]+'''UPGRADING FROM THE V118 TEN-SPOKE BUILD?
Replace only the tires. For existing rims use 05 Wheels / A, lettering up.
For a new dual-material print use option B or its H2D project.

'''+s[s.index('FIRST BUILD'):]).encode()
 p='07 Guides/Build guide.txt'
 s=d[p].decode().replace('V118 BUILD','V120 BUILD').replace('The comparison shows V117 on the left and V118 on the right. ','')
 d[p]=s.replace('3  Drivetrain',(Path('tools120/README.md').read_text().split('Extract the compressed')[0]+'\n3  Drivetrain')).encode()
 assert len([k for k in d if k.endswith('.stl')])==23 and sum(k.endswith('.stl') and old.get(k)==v for k,v in d.items())==18
 assert all(k in d for k in old if not k.endswith('.png'))
 d[check]=''.join(sha(b)+'  '+p+'\n' for p,b in sorted(d.items())).encode()
 with ZipFile(name+'.zip','w',ZIP_DEFLATED,compresslevel=2) as z:
  for p,b in sorted(d.items()):z.writestr(name+'/'+p,b)
 with ZipFile(name+'.zip') as z:
  assert z.testzip() is None and all(z.read(name+'/'+p)==b for p,b in d.items())
 print(name,len(d),'verified')
