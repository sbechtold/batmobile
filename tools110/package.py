from pathlib import Path
import zipfile,hashlib,re
sha=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile('Batmobile-V109-Complete.zip') as z:
 f={i.split('/',1)[1]:z.read(i) for i in z.namelist() if not i.endswith('/')}
for l in f.pop('SHA256SUMS.txt').decode().splitlines():
 h,n=l.split('  ',1);assert sha(f[n])==h
for n in list(f):
 if n.startswith('tools109/') or n in ['CAD/V109.blend','STL/battery-screw-down-strap.stl','CAD/battery-screw-down-strap.step']:del f[n]
for n in ['STL/V110-battery-bucket.stl','CAD/V110.blend','Views/V110-installed.png','Views/V110-bucket.png']:
 f[n]=Path('out',Path(n).name).read_bytes()
for n in ['README.md','ACCESS.md','PRINT.md']:
 s=f[n].decode().replace('battery-screw-down-strap.stl | 2 | Battery','V110-battery-bucket.stl | 1 | Battery bucket').replace('V109.blend','V110.blend').replace('Start with FLOOR.md','Start with BUCKET.md, FLOOR.md').replace('Two battery screw-down straps, two copies','One V110 battery bucket per BUCKET.md and two copies').replace('PETG, supplied orientation with the flat 8 mm extrusion face on the bed','PETG, bucket roof on bed and flat 8 mm motor strap face on bed').replace('Fit the two straps at X −43.24 and −11.24.','Install the bucket per BUCKET.md.').replace('Install the existing two battery straps once, with the battery removed. They form the ceiling.','Install the V110 bucket per BUCKET.md with the battery removed.').replace('before securing straps','before securing the bucket').replace('V109 •','V110 •').replace('V107 battery access','V110 battery access')
 f[n]=s.encode()
f['BUCKET.md']=Path('tools110/README.md').read_bytes()
f['Checks/V110.txt']=Path('tools110/results.txt').read_bytes()
for p in Path('tools110').glob('*.py'):f[str(p)]=p.read_bytes()
assert set('STL/'+x for x in re.findall(r'^\| ([^ ]+\.stl) ',f['README.md'].decode(),re.M))=={n for n in f if n.endswith('.stl')}
assert sum(n.endswith('.stl') for n in f)==17
f['SHA256SUMS.txt']=''.join(sha(v)+'  '+k+'\n' for k,v in sorted(f.items())).encode()
path='Batmobile-V110-Complete.zip'
with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
 for k,v in f.items():z.writestr('V110/'+k,v)
with zipfile.ZipFile(path) as z:
 assert len(z.namelist())==len(f) and z.testzip() is None
 for k,v in f.items():assert sha(z.read('V110/'+k))==sha(v)
print(len(f),sha(Path(path).read_bytes()))
