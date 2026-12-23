from pathlib import Path
import zipfile,hashlib,re
sha=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile('Batmobile-V108-Complete.zip') as z:
 f={i.split('/',1)[1]:z.read(i) for i in z.namelist() if not i.endswith('/')}
for l in f.pop('SHA256SUMS.txt').decode().splitlines():
 h,n=l.split('  ',1);assert sha(f[n])==h
for n in list(f):
 if n.startswith(('tools108/','Views/')) or n in ['STL/V108-shell.stl','STL/V107-chassis.stl','CAD/V108.blend','H2D-V108-Light.3mf','LIGHT.md']:del f[n]
for n in ['STL/V109-shell.stl','STL/V109-chassis.stl','CAD/V109.blend','Views/V109-fit.png','H2D-V109-Light.3mf']:
 f[n]=Path('out',Path(n).name).read_bytes()
for n in ['README.md','ACCESS.md','PRINT.md']:
 s=f[n].decode().replace('V108','V109').replace('V107-chassis','V109-chassis').replace('V107 chassis','V109 chassis').replace('V107, 5 mm','V109, 5 mm').replace('LIGHT.md','FLOOR.md').replace('the three inspection renders','the floor comparison').replace('The V109 chassis and hatch still apply.','Keep the V107 hatch.')
 f[n]=s.encode()
f['FLOOR.md']=Path('tools109/README.md').read_bytes()
f['Checks/V109.txt']=Path('tools109/results.txt').read_bytes()
for p in Path('tools109').glob('*.py'):f[str(p)]=p.read_bytes()
assert set('STL/'+x for x in re.findall(r'^\| ([^ ]+\.stl) ',f['README.md'].decode(),re.M))=={n for n in f if n.endswith('.stl')}
assert sum(n.endswith('.stl') for n in f)==17
f['SHA256SUMS.txt']=''.join(sha(v)+'  '+k+'\n' for k,v in sorted(f.items())).encode()
path='Batmobile-V109-Complete.zip'
with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
 for k,v in f.items():z.writestr('V109/'+k,v)
with zipfile.ZipFile(path) as z:
 assert len(z.namelist())==len(f) and z.testzip() is None
 for k,v in f.items():assert sha(z.read('V109/'+k))==sha(v)
print(len(f),sha(Path(path).read_bytes()))
