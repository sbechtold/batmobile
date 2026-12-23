from pathlib import Path
import zipfile,hashlib,re
sha=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile('Batmobile-V111-Complete.zip') as z:
 f={i.split('/',1)[1]:z.read(i) for i in z.namelist() if not i.endswith('/')}
for l in f.pop('SHA256SUMS.txt').decode().splitlines():
 h,n=l.split('  ',1);assert sha(f[n])==h
for n in list(f):
 if n.startswith(('tools111/','Views/')) or n in ['CAD/V111.blend','STL/V111-battery-bucket.stl','STL/V109-chassis.stl','STL/V107-hatch.stl','Checks/V111.txt','ACCESS.md','BUCKET.md']:del f[n]
for n in ['STL/V112-bucket.stl','STL/V112-chassis.stl','STL/V112-hatch.stl','CAD/V112.blend']+['Views/V112-'+tag+'.png' for tag in ['angle','gap','route','open']]:
 f[n]=Path('out',Path(n).name).read_bytes()
for n in ['README.md','PRINT.md','FLOOR.md']:
 s=f[n].decode().replace('V111-battery-bucket','V112-bucket').replace('V111','V112').replace('V109-chassis','V112-chassis').replace('V107-hatch','V112-hatch').replace('V109 chassis','V112 chassis').replace('V107 hatch','V112 hatch').replace('V109, 5','V112, 5').replace('BUCKET.md, FLOOR.md and ACCESS.md','WIRING.md and FLOOR.md').replace('ACCESS.md','WIRING.md').replace('BUCKET.md','WIRING.md').replace('X −61 ','X −63.1 ').replace('the floor comparison and three bucket views','four wiring views').replace('Switch fasteners, terminals, inserts and wiring are not modeled solids.','Switch fasteners and inserts are omitted. Wiring and terminal locations are estimates.')
 if n=='FLOOR.md':s=s.split('## Build and validation')[0].replace('V109 •','V112 •')
 f[n]=s.encode()
f['WIRING.md']=Path('tools112/README.md').read_bytes()
f['Checks/V112.txt']=Path('tools112/results.txt').read_bytes()
for p in Path('tools112').glob('*.py'):f[str(p)]=p.read_bytes()
assert set('STL/'+x for x in re.findall(r'^\| ([^ ]+\.stl) ',f['README.md'].decode(),re.M))=={n for n in f if n.endswith('.stl')}
assert sum(n.endswith('.stl') for n in f)==17
f['SHA256SUMS.txt']=''.join(sha(v)+'  '+k+'\n' for k,v in sorted(f.items())).encode()
path='Batmobile-V112-Complete.zip'
with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
 for k,v in f.items():z.writestr('V112/'+k,v)
with zipfile.ZipFile(path) as z:
 assert len(z.namelist())==len(f) and z.testzip() is None
 for k,v in f.items():assert sha(z.read('V112/'+k))==sha(v)
print(len(f),sha(Path(path).read_bytes()))
