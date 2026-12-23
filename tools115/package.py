from pathlib import Path
import zipfile,hashlib,re,io,trimesh as t
sha=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile('Batmobile-V113-Complete.zip') as z:
 f={n[5:]:z.read(n) for n in z.namelist()}
for line in f.pop('SHA256SUMS.txt').decode().splitlines():
 h,k=line.split('  ',1);assert h==sha(f[k])
for k in ['STL/V109-shell.stl','STL/rim-x4.stl','CAD/rim-x4.step','H2D-V109-Light.3mf','CAD/V113.blend']:del f[k]
for file in ['STL/V115-shell.stl','STL/V115-rim-x4.stl','CAD/V115-rim-x4.step','CAD/V115.blend','H2D-V115-Access.3mf','Views/V115-underside.png','Views/V115-rims.png']:
 f[file]=Path('out',Path(file).name).read_bytes()
for p in Path('out/Wheel-options').glob('*'):f['Wheel-options/'+p.name]=p.read_bytes()
for k in ['README.md','PRINT.md','FLOOR.md','WIRING.md']:
 s=f[k].decode().replace('V109 shell','V115 shell').replace('V109-shell','V115-shell').replace('V109-Light','V115-Access').replace('rim-x4.stl','V115-rim-x4.stl').replace('V113.blend','V115.blend').replace('four B rims','four V115 rims').replace('V113 • Complete','V115 • Complete').replace('Start with','Read V115.md first. Continue with')
 f[k]=s.encode()
f['V115.md']=Path('tools115/README.md').read_bytes()
for p in Path('tools115').glob('*'):
 if p.is_file():f[str(p)]=p.read_bytes()
g={k:v for k,v in f.items() if k.startswith('STL/')}
assert len(g)==17 and set(k[4:] for k in g)==set(re.findall(r'^\| (\S+\.stl) ',f['README.md'].decode(),re.M))
a=zipfile.ZipFile(io.BytesIO(f['Wheel-options/Aligned-STLs.zip']))
g.update({'Aligned-Wheels/'+k:a.read(k) for k in a.namelist() if k.endswith('.stl')})
assert len(g)==23
for k,b in g.items():
 m=t.load(io.BytesIO(b),file_type='stl')
 assert m.is_volume and m.area_faces.min()>0 and m.body_count==(4 if 'All-4' in k else 1),k
print('23 meshes passed',flush=True)
for k in ['README.md','PRINT.md','DRIVE.md','FLOOR.md','WIRING.md','SPRING.md','V115.md','Wheel-options/PRINT.md']:g[k]=f[k]
g['START-HERE.txt']=b'STL review only. Read V115.md and the README quantities. Import aligned pairs together as parts of one object. CAD, print projects and views referenced in the guides are in the separate complete kit.'
for bundle,suffix in [(g,'Slicer-STLs'),(f,'Complete')]:
 bundle['SHA256SUMS.txt']=''.join(sha(v)+'  '+k+'\n' for k,v in sorted(bundle.items())).encode()
 path='Batmobile-V115-'+suffix+'.zip'
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
  for k,v in bundle.items():z.writestr('V115/'+k,v)
 with zipfile.ZipFile(path) as z:
  assert len(z.namelist())==len(bundle) and z.testzip()==None
  for k,v in bundle.items():assert sha(z.read('V115/'+k))==sha(v)
 print(path,len(bundle),'verified',flush=True)
