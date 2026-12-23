from pathlib import Path
from hashlib import sha256
import zipfile as z,shutil,sys
D=Path('kit174')
src=Path('Batmobile-V123-Full-Kit.zip')
def sha(b):return sha256(b).hexdigest()
assert sha(src.read_bytes())=='dc2fd9db8974f6e2a1e91d4ac06f609739270cf54091e336ea3854cb7c153e51'
name='Batmobile-V174-Complete'
dst=Path('release174')/name
dst.mkdir(parents=True,exist_ok=False)
with z.ZipFile(src) as arc:
 d={n.partition('/')[2]:arc.read(n) for n in arc.namelist() if not n.endswith('/')}
 for line in d['07 Guides/File checksums.sha256'].decode().splitlines():
  h,p=line.split('  ',1);assert sha(d[p])==h
def put(p,b):
 file=dst/p;file.parent.mkdir(parents=True,exist_ok=True)
 assert not file.exists(),file
 file.write_bytes(b.encode() if isinstance(b,str) else b)
for p,b in d.items():
 if p[:2] in ['02','03','04','05','06','08'] and '1x Full set' not in p and 'Shell only' not in p:put(p,b)
 if p.startswith('10 Engineering/CAD/') and not p.endswith('.blend'):put(p,b)
 if p.startswith('09 Pictures/') and p.split('/')[-1] in ['Concave rim.png','tread.png','wheels.png']:put(p,b)
for path,file,h in [('01 Body/1x Body shell.stl','out/V174-shell.stl','8cd00918bb72cecac510cd1e8ef6199b69ff897d55506fccd24ab5c7eb5b1954'),('01 Body/1x Chassis.stl','out/V160-chassis.stl','59c8e23b6142a6f8a0ce690ba377b2b5000d05c818edaa2fa4fbb3bcc24f0cb5'),('08 H2D/Wheels - choose one layout/1x Full set.3mf','h2d-wheels/H2D-Wheels.3mf','8c7dc13f733e6c1c0d5ce941a732f9d272bc69fe0b7e39c8b6428fcbfa073742')]:
 b=Path(file).read_bytes();assert sha(b)==h;put(path,b)
with z.ZipFile('h2d-wheels/H2D-Aligned-STLs.zip') as w:
 for k in ['Rims-PETG.stl','Tires-TPU.stl']:put('05 Wheels/B - Print together/1x Full set/'+k,w.read(k))
 put('07 Guides/H2D wheels.md',w.read('PRINT.md').decode().replace('H2D-Wheels.3mf','08 H2D / Wheels - choose one layout / 1x Full set.3mf').split('Rebuild from')[0])
put('08 H2D/1x Shell only.3mf',Path('out/V174-shell.3mf').read_bytes())
put('10 Engineering/CAD/Full car assembly.blend',Path('out/Assembly174.blend').read_bytes())
put('09 Pictures/Insert inspection.png',Path('out/V174-inspection.png').read_bytes())
p='00 START HERE.txt';s=d[p].decode().replace('V123','V174',1)
s=s[:s.index('UPGRADING')]+'''CURRENT MATCHED SET
Use the unchanged V174 body with the V160 chassis. The front body screws
are now at X -82.5, Y +/-7.25. Use the wide V123 hatch and V113 box.
Check 07 Guides / Build guide.txt for the hardware and print orientations.
Start with the rear drive jig and one wheel. Check fit before long prints.
This kit contains models and settings. Slice for your printer before use.

'''+s[s.index('FIRST BUILD'):]
put(p,s[:s.index('09 PICTURES')]+'''09 PICTURES   /   Insert and wheel details
10 ENGINEERING   /   CAD, assembly and digital fit report
  Unhide V174-shell in the Blender assembly to inspect the complete car.
  The shell is positioned 5 mm above the road in this reference scene.
  Use the print files in 01 through 05 or the H2D alternatives in 08.
''')
p='07 Guides/Build guide.txt';s=d[p].decode().replace('V123 BUILD','V174 BUILD').replace('V116 shell','V174 shell').replace('V123 chassis','V160 chassis').replace('226.53 × 96.93','226.48 × 96.56')
s=s[:s.index('V116 smooths')]+'Use all six mounts. Only the V160 chassis matches this front layout.\n\n'+s[s.index('For the H2D'):]
s=s[:s.index('Estimated plastic')]+s[s.index('Rim\n'):]
s=s.replace('See results.txt for modeled overlap at the shared boundary.','See the fit report in 10 Engineering.').replace('Install inserts flush at X −95 and 91, Y ±23, plus X21 at Y ±21.','Install shell inserts flush from below at X −82.5, Y ±7.25, X 21, Y ±21 and X 91, Y ±23.').replace('with 0.28 perimeter allowance','with all six holes aligned')
s=s.replace('The comparison picture shows the original tab on the left and the new one on the right.','Check tab seating along both edges.').replace('The new tabs','The wide tabs').replace('V123 battery hatch and chassis','V123 battery hatch on V160 chassis').replace('Replace the hatch and chassis together.','Use the supplied hatch and chassis together.')
s=s.replace('Switch fasteners and inserts are omitted.', 'The CAD preview omits switch fasteners, the spring and inserts.').replace('The old lettering sample is retired.','')
put(p,s)
for n in ['Fit report.txt','Sources.txt','Measurements.txt']:put('10 Engineering/'+n,(D/n).read_bytes())
for n in ['Drive.md','Spring.md']:put('07 Guides/'+n,(D/n).read_bytes())
def manifest():
 return {str(p.relative_to(dst)):sha(p.read_bytes()) for p in sorted(dst.rglob('*')) if p.is_file()}
m=manifest()
assert sum(p.endswith('.stl') for p in m)==23 and sum(p.endswith('.3mf') for p in m)==5
assert sum(int(p.split('/')[-1][0]) for p in m if p.endswith('.stl') and p[:2] in ('01','02','03','04','05') and 'B - Print' not in p)==26
put('07 Guides/File checksums.sha256',''.join(h+'  '+p+'\n' for p,h in m.items()))
m=manifest()
archive=Path(name+'.zip')
with z.ZipFile(archive,'w') as w:
 for k in m:
  w.writestr(z.ZipInfo(name+'/'+k),(dst/k).read_bytes(),z.ZIP_STORED if k.endswith(('.blend','.3mf','.png')) else z.ZIP_DEFLATED,compresslevel=5)
with z.ZipFile(archive) as w:
 assert len(w.namelist())==len(m)
 for p,h in m.items():assert sha(w.read(name+'/'+p))==h
 print('Verified',len(m),'files',archive.stat().st_size)
Path(str(archive)+'.sha256').write_text(sha(archive.read_bytes())+'  '+archive.name+'\n')
