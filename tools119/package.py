from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from hashlib import sha256
def sha(b):return sha256(b).hexdigest()
w=Path('out119/Wheel-options')
for kind in ('STL','Full'):
 name='Batmobile-V119-'+kind+'-Kit'
 with ZipFile(name.replace('119','118')+'.zip') as z:
  d={p.split('/',1)[1]:z.read(p) for p in z.namelist() if not p.endswith('/')}
 check='07 Guides/File checksums.sha256'
 for line in d.pop(check).decode().splitlines():
  h,p=line.split('  ',1)
  assert sha(d[p])==h
 old=d.copy()
 def change(p,f):
  assert p in d
  d[p.replace('Concave 10-spoke','Concave 5-spoke')]=Path(f).read_bytes()
  if 'Concave 10-spoke' in p:del d[p]
 change('05 Wheels/A - Snap on/4x Concave 10-spoke rim PETG.stl','out/V119-rim-x4.stl')
 with ZipFile(w/'Aligned-STLs.zip') as z:
  for folder,label,src in [('1x Full set','Full set','All-4-Wheels'),('2x Front 26mm','Front 26mm','Front-26mm'),('2x Rear 30.25mm','Rear 30.25mm','Rear-30.25mm')]:
   prefix='05 Wheels/B - Print together/'+folder+'/'+label+' '
   assert d[prefix+'Tire-TPU.stl']==z.read(src+'/Tire-TPU.stl')
   d[prefix+'Rim-PETG.stl']=z.read(src+'/Rim-PETG.stl')
   if kind=='Full':change('08 H2D/Wheels - choose one layout/'+folder+'.3mf',w/(src+'.3mf'))
 if kind=='Full':
  change('10 Engineering/CAD/Concave 10-spoke rim PETG.step','out/V119-rim-x4.step')
  change('10 Engineering/CAD/Full car assembly.blend','out/V119.blend')
  change('09 Pictures/Rim comparison - new on right.png','out/V119-rims.png')
  d['09 Pictures/Concave rim.png']=Path('out/V119-bowl.png').read_bytes()
  d['09 Pictures/Rim face.png']=Path('out/V119-front.png').read_bytes()
  for f in Path('tools119').iterdir():
   if f.is_file():d['10 Engineering/Archive/'+str(f)]=f.read_bytes()
  d['10 Engineering/Source.txt']=b'V119 rim tools in Archive/tools119. Base https://github.com/sbechtold/batmobile/tree/ac33432e12007e64695b65e85d3a2376e39ddb37\n'
 p='00 START HERE.txt'
 s=d[p].decode().replace('V118','V119',1)
 d[p]=(s[:s.index('UPGRADING')]+'''UPGRADING FROM V116 THROUGH V118?
Replace just the four rims. Keep your tires if using snap-on wheels.
From V115, also replace the shell. No bearings or locking collars needed.

'''+s[s.index('FIRST BUILD'):]).encode()
 p='07 Guides/Build guide.txt'
 s=d[p].decode().replace('V118 BUILD','V119 BUILD').replace('four V118 rims','four V119 rims')
 d[p]=(s[:s.index('Print four V118 concave')]+'''Print four V119 concave rims or use one dual-material layout. The comparison shows V118 on the left and V119 on the right. Five broad spokes have 0.78 mm wide channels cut 0.42 mm deep. The triangular recesses are 2.10 mm deep with closed backs. The central post stands 3.36 mm above the spoke shoulders at the bowl bottom. '''+s[s.index('The central M2'):].replace('ten spokes','five spokes')).encode()
 assert sum(k.endswith('.stl') for k in d)==23 and sum(k.endswith('.stl') and old.get(k)==v for k,v in d.items())==19
 d[check]=''.join(sha(b)+'  '+p+'\n' for p,b in sorted(d.items())).encode()
 with ZipFile(name+'.zip','w',ZIP_DEFLATED,compresslevel=2) as z:
  for p,b in sorted(d.items()):z.writestr(name+'/'+p,b)
 with ZipFile(name+'.zip') as z:
  assert z.testzip() is None and all(z.read(name+'/'+p)==b for p,b in d.items())
 print(name,len(d),'verified')
