"""Run from repo root with Batmobile-V174-Complete.zip in cwd. Python 3 standard library."""
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
from hashlib import sha256
import struct,xml.etree.ElementTree as E,io,collections
P=Path(__file__).resolve().parent
R=Path('tools/rear-sleeves')
if not R.exists(): R=Path('.')
def sha(b):return sha256(b).hexdigest()
def archive(name,h):
 p=Path(name)
 assert sha(p.read_bytes())==h,p
 return ZipFile(p)
v=archive('Batmobile-V174-Complete.zip','13e7a2d636323694696631e6cf6acbfb56a33862a99820a127d10e0604894797')
w=archive('tools175/Batmobile-V175-Wheels.zip' if Path('tools175/Batmobile-V175-Wheels.zip').exists() else 'Batmobile-V175-Wheels.zip','62d771b794634d22d239ac5b9134915a1b176536515ceef0bae8460ef25fa0c5')
e=archive(R/'captive/MR106ZZ-Rear-Captive-E.zip','fba6bc8b0eeb9529c7a1a9d459261143e46611992bedf0052712f8955f55291f')
f=archive(R/'flat/Flat-Bearing-Caps-F.zip','edb68767b0b3d793342aec03b534b3fbab9b283318c20bea93c94c7867be97d5')
i=archive(R/'narrow/Rear-I-Narrow.zip','841f37ac3ba11101caa5596e30e58faca9b6827ee6edd37b4d880e179e9027f2')
root='Batmobile-V174-Complete/'
def old(n):return v.read(root+n)
def write(z,k,b,method=ZIP_DEFLATED):z.writestr(ZipInfo(k),b,compress_type=method)
gears='V176-PETG-CF-Gears.3mf'
model=E.Element('model',unit='millimeter',xmlns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02')
res=E.SubElement(model,'resources');build=E.SubElement(model,'build')
meshes=[]
for j,(n,label,x) in enumerate([('Compound gear 11T-7T','V102 Compound 11T-7T PETG-CF',135),('Rear bevel gear 14T','V106 Bicone 14T PETG-CF',165)],1):
 b=old('04 Drive/1x '+n+'.stl')
 vertices={};faces=[]
 for row in struct.iter_unpack('<12x9f2x',b[84:]):
  faces.append(tuple(vertices.setdefault(row[k:k+3],len(vertices)) for k in (0,3,6)))
 assert len(faces)==struct.unpack_from('<I',b,80)[0]
 meshes.append((list(vertices),faces))
 mesh=E.SubElement(E.SubElement(res,'object',id=str(j),type='model',name=label),'mesh')
 vs=E.SubElement(mesh,'vertices');fs=E.SubElement(mesh,'triangles')
 for a,c,d in vertices:E.SubElement(vs,'vertex',x=str(a),y=str(c),z=str(d))
 for a,c,d in faces:E.SubElement(fs,'triangle',v1=str(a),v2=str(c),v3=str(d))
 E.SubElement(build,'item',objectid=str(j),transform=f'1 0 0 0 1 0 0 0 1 {x} 150 0')
with ZipFile(P/gears,'w') as z:
 template=ZipFile(io.BytesIO(i.read('3MF/Rear-I-Narrow.3mf')))
 for n in ['[Content_Types].xml','_rels/.rels']:write(z,n,template.read(n),0)
 write(z,'3D/3dmodel.model',E.tostring(model,encoding='UTF-8',xml_declaration=True))
check=E.fromstring(ZipFile(P/gears).read('3D/3dmodel.model'))
assert len(check[0])==len(check[1])==2
right=0
for o,item,(vs,fs) in zip(check[0],check[1],meshes):
 assert o.get('id')==item.get('objectid')
 assert vs==[tuple(float(p.get(k)) for k in 'xyz') for p in o[0][0]]
 assert fs==[tuple(int(t.get(k)) for k in ('v1','v2','v3')) for t in o[0][1]]
 edges=collections.Counter((a,b) for tri in fs for a,b in zip(tri,tri[1:]+tri[:1]))
 assert all(a!=b and n==edges[b,a]==1 for (a,b),n in edges.items())
 x=float(item.get('transform').split()[-3])
 assert min(p[2] for p in vs)==0 and min(p[0] for p in vs)+x>right+10
 right=x+max(p[0] for p in vs)
 print(o.get('name'),len(fs),max(p[2] for p in vs),flush=True)
print(gears,sha((P/gears).read_bytes()),flush=True)
files={}
for name in v.namelist():
 n=name[len(root):]
 if n.startswith(('01 Body/1x Body shell','02 Power/','03 Axles/1x Front','04 Drive/','08 H2D/1x Shell','09 Pictures/Insert','03 Axles/4x')):
  files[n.replace('4x Axle cap','2x Front axle cap').replace('2x Spring','1x Spring')]=v.read(name)
 if '/CAD/' in n and n.split('/')[-1].startswith(('Axle cap','Compound','Front axle','Motor strap','Rear bevel','Spring seat','Switch riser')):
  files[n]=v.read(name)
files['01 Body/1x Chassis-E.stl']=e.read('STL/Chassis-E.stl')
files['06 Optional/Seat check E.stl']=e.read('STL/Optional-Seat-Test.stl')
files['08 H2D/02-Chassis.3mf']=e.read('3MF/02-Chassis.3mf')
for z in [i,f]:
 for n in z.namelist():
  if n.startswith('STL/'):files['03 Axles/'+('2x ' if 'Sleeve' in n else '1x ')+n[4:]]=z.read(n)
  if n.startswith('3MF/'):files['08 H2D/'+n[4:]]=z.read(n)
for n in w.namelist():
 if n.endswith(('.3mf','.stl')):files['05 Wheels/'+n]=w.read(n)
files['08 H2D/'+gears]=(P/gears).read_bytes()
files['07 Guides/Rear checks.txt']=i.read('Checks.txt')
files['07 Guides/Wheels.md']=('# V175 narrow wheels\n\nUse one method at 100%. Use E chassis, V95 front and I rear.\n\n'+w.read('README.md').decode().split('## H2D')[1].split('## Reproduction')[0].replace(' dual material','## H2D dual material').replace('The shaft extends 2 mm further out of the socket on the inboard side.','Rear sleeve ends 0.15 mm inboard of the rim.')).encode()
l=old('07 Guides/Build guide.txt').decode().splitlines()
def lines(a,b):return '\n'.join(l[a-1:b]).replace('V160','E').replace('section 6','the battery section').replace('section 3','the drive section')
guide='\n\n'.join(['V176   /   Assembly and calibration   /   mm','Hardware',lines(11,11),'Two MR106ZZ bearings 6 × 10 × 3 and one 7 mm free spring, Ø6 OD with 0.5 wire. One V105 seat.',lines(13,15),'Shell',lines(24,24),'Drive section', (P/'Drive.md').read_text(), 'Battery section',lines(87,105),'Final assembly',lines(115,120).replace('The CAD preview omits switch fasteners, the spring and inserts. ','')])
files['07 Guides/Build guide.txt']=guide.encode()
files['07 Guides/Drive.md']=(P/'Drive.md').read_bytes()
parts=sorted(n for n in files if n.endswith('.stl') and not n.startswith('06'))
assert len(parts)==19,parts
files['00 START HERE.txt']=('''V176   /   1989 Batmobile   /   Final print set
Source 57011ffa776578ddb322e43c52c9b6bfcd7a5012
V174 exterior • E chassis • F rear caps • I split axle • V175 narrow rims and tires
V95 front • V102 compound • V106 bicone • V105 single seat • V113 box • V123 hatch • V96 riser

Start with 07 Guides/Build guide.txt and Wheels.md. Read Drive.md before slicing.
Print at 100%. Optional E coupon checks the bearing pockets before a long print.
For one car use the following counts. Each STL supplies one piece.
'''+ '\n'.join('[ ] '+n for n in parts)+'''

Plate substitutions • use once in place of the matching STLs
08 H2D shell and chassis each replace their matching STL.
Flat-Bearing-Caps-F replaces both rear caps. Rear-I-Narrow replaces two sleeves and the hex.
V176-PETG-CF-Gears replaces the compound and bicone only. Print the single spring seat separately.
05 Wheels full set replaces all eight wheel pieces. Single wheel plates are for calibration.
Slice locally with your own material presets. Check the loaded car before applying power.
The engineering folder contains compatible component sources where available.
The complete shell, chassis and conversion meshes are supplied in print folders.
The PETG-CF gear pair still needs a physical wear and running test.
''').encode()
files['SHA256SUMS.txt']=''.join(sha(b)+'  '+n+'\n' for n,b in sorted(files.items())).encode()
dest=P/'Batmobile-V176-Complete.zip'
prefix=dest.stem+'/'
with ZipFile(dest,'w') as z:
 for n,b in sorted(files.items()):write(z,prefix+n,b,0 if n.endswith('.3mf') else ZIP_DEFLATED)
with ZipFile(dest) as z:
 assert sorted(z.namelist())==sorted(prefix+n for n in files)
 for n,b in files.items():assert sha(z.read(prefix+n))==sha(b)
 assert sha(files['01 Body/1x Body shell.stl'])=='8cd00918bb72cecac510cd1e8ef6199b69ff897d55506fccd24ab5c7eb5b1954'
print(len(files),dest,sha(dest.read_bytes()))
