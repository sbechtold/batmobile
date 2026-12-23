from pathlib import Path
import zipfile,hashlib,re
sha=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile('Batmobile-V112-Complete.zip') as z:
 f={i.split('/',1)[1]:z.read(i) for i in z.namelist() if not i.endswith('/')}
for l in f.pop('SHA256SUMS.txt').decode().splitlines():
 h,n=l.split('  ',1);assert sha(f[n])==h
for n in list(f):
 if n.startswith(('tools112/','Views/','STL/V112-')) or n in ['CAD/V112.blend','Checks/V112.txt']:del f[n]
for n in ['STL/V113-box.stl','STL/V113-chassis.stl','STL/V113-hatch.stl','CAD/V113.blend']+['Views/V113-'+tag+'.png' for tag in ['installed','detail','box','interior']]:
 f[n]=Path('out',Path(n).name).read_bytes()
for n in ['README.md','PRINT.md','FLOOR.md']:
 s=f[n].decode().replace('V112-bucket','V113-box').replace('V112','V113').replace('bucket','box').replace('Battery box','Enclosed battery box').replace('modeled 9 V battery body 51 × 26 × 17), connector','9 V battery and plug together 51 × 26 × 17)').replace('four wiring views','four box and wiring views')
 if n=='FLOOR.md':s=re.sub('All changes are between.*?slicing[.]','The central floor perimeter is unchanged from V109.',s)
 f[n]=s.encode()
f['WIRING.md']=Path('tools113/README.md').read_bytes()
f['Checks/V113.txt']=Path('tools113/results.txt').read_bytes()
for p in Path('tools113').glob('*.py'):f[str(p)]=p.read_bytes()
assert set('STL/'+x for x in re.findall(r'^\| ([^ ]+\.stl) ',f['README.md'].decode(),re.M))=={n for n in f if n.endswith('.stl')}
assert sum(n.endswith('.stl') for n in f)==17
f['SHA256SUMS.txt']=''.join(sha(v)+'  '+k+'\n' for k,v in sorted(f.items())).encode()
path='Batmobile-V113-Complete.zip'
with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
 for k,v in f.items():z.writestr('V113/'+k,v)
with zipfile.ZipFile(path) as z:
 assert len(z.namelist())==len(f) and z.testzip() is None
 for k,v in f.items():assert sha(z.read('V113/'+k))==sha(v)
print(len(f),sha(Path(path).read_bytes()))
