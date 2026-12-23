from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from hashlib import sha256
def sha(b):return sha256(b).hexdigest()
w=Path('out118/Wheel-options')
for kind in ('STL','Full'):
 name='Batmobile-V118-'+kind+'-Kit'
 with ZipFile(name.replace('118','117')+'.zip') as z:
  d={p.split('/',1)[1]:z.read(p) for p in z.namelist() if not p.endswith('/')}
 check='07 Guides/File checksums.sha256'
 for line in d.pop(check).decode().splitlines():
  h,p=line.split('  ',1)
  assert sha(d[p])==h
 old=d.copy()
 def change(p,f):
  assert p in d
  d[p.replace('Domed 10-spoke','Concave 10-spoke')]=Path(f).read_bytes()
  if 'Domed 10-spoke' in p:del d[p]
 change('05 Wheels/A - Snap on/4x Domed 10-spoke rim PETG.stl','out/V118-rim-x4.stl')
 with ZipFile(w/'Aligned-STLs.zip') as z:
  for folder,label,src in [('1x Full set','Full set','All-4-Wheels'),('2x Front 26mm','Front 26mm','Front-26mm'),('2x Rear 30.25mm','Rear 30.25mm','Rear-30.25mm')]:
   prefix='05 Wheels/B - Print together/'+folder+'/'+label+' '
   assert d[prefix+'Tire-TPU.stl']==z.read(src+'/Tire-TPU.stl')
   d[prefix+'Rim-PETG.stl']=z.read(src+'/Rim-PETG.stl')
   if kind=='Full':change('08 H2D/Wheels - choose one layout/'+folder+'.3mf',w/(src+'.3mf'))
 if kind=='Full':
  change('10 Engineering/CAD/Domed 10-spoke rim PETG.step','out/V118-rim-x4.step')
  change('10 Engineering/CAD/Full car assembly.blend','out/V118.blend')
  change('09 Pictures/Rim comparison - new on right.png','out/V118-rims.png')
  del d['09 Pictures/Domed rim.png']
  d['09 Pictures/Concave rim.png']=Path('out/V118-bowl.png').read_bytes()
  for f in Path('tools118').iterdir():
   if f.is_file():d['10 Engineering/Archive/'+str(f)]=f.read_bytes()
  d['10 Engineering/Source.txt']=b'V118 rim tools in Archive/tools118. Base https://github.com/sbechtold/batmobile/tree/acecaacd2094168c79fc40b80d3894d0e6e4ba0e\n'
 p='00 START HERE.txt'
 s=d[p].decode().replace('V117','V118',1)
 d[p]=(s[:s.index('UPGRADING')]+'''UPGRADING FROM V116 OR V117?
Replace just the four rims. Keep your tires if using snap-on wheels.
From V115, also replace the shell. No bearings or locking collars needed.

'''+s[s.index('FIRST BUILD'):]).encode()
 p='07 Guides/Build guide.txt'
 s=d[p].decode().replace('V117 BUILD','V118 BUILD').replace('four V117 rims','four V118 rims')
 d[p]=(s[:s.index('Print four V117 domed')]+'''Print four V118 concave rims or use one dual-material layout. The comparison shows V117 on the left and V118 on the right. Ten radial spokes follow the bowl over a continuous web with 1.45 mm relief. The central post stands 3.36 mm above the low point of each spoke. '''+s[s.index('The central M2'):].replace('seven slots','ten spokes')).encode()
 assert sum(k.endswith('.stl') for k in d)==23 and sum(k.endswith('.stl') and old.get(k)==v for k,v in d.items())==19
 d[check]=''.join(sha(b)+'  '+p+'\n' for p,b in sorted(d.items())).encode()
 with ZipFile(name+'.zip','w',ZIP_DEFLATED,compresslevel=2) as z:
  for p,b in sorted(d.items()):z.writestr(name+'/'+p,b)
 with ZipFile(name+'.zip') as z:
  assert z.testzip() is None and all(z.read(name+'/'+p)==b for p,b in d.items())
 print(name,len(d),'verified')
