from pathlib import Path
import zipfile,hashlib,re
sha=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile('Batmobile-V110-Complete.zip') as z:
 f={i.split('/',1)[1]:z.read(i) for i in z.namelist() if not i.endswith('/')}
for l in f.pop('SHA256SUMS.txt').decode().splitlines():
 h,n=l.split('  ',1);assert sha(f[n])==h
for n in list(f):
 if n.startswith(('tools110/','Views/V110-')) or n in ['CAD/V110.blend','STL/V110-battery-bucket.stl','Checks/V110.txt']:del f[n]
for n in ['STL/V111-battery-bucket.stl','CAD/V111.blend','Views/V111-installed.png','Views/V111-top.png','Views/V111-bucket.png']:
 f[n]=Path('out',Path(n).name).read_bytes()
for n in ['README.md','ACCESS.md','PRINT.md']:
 f[n]=f[n].replace(b'V110',b'V111').replace(b'Views contains the floor comparison',b'Views contains the floor comparison and three bucket views')
f['BUCKET.md']=Path('tools111/README.md').read_bytes()
f['Checks/V111.txt']=Path('tools111/results.txt').read_bytes()
for p in Path('tools111').glob('*.py'):f[str(p)]=p.read_bytes()
assert set('STL/'+x for x in re.findall(r'^\| ([^ ]+\.stl) ',f['README.md'].decode(),re.M))=={n for n in f if n.endswith('.stl')}
assert sum(n.endswith('.stl') for n in f)==17
f['SHA256SUMS.txt']=''.join(sha(v)+'  '+k+'\n' for k,v in sorted(f.items())).encode()
path='Batmobile-V111-Complete.zip'
with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
 for k,v in f.items():z.writestr('V111/'+k,v)
with zipfile.ZipFile(path) as z:
 assert len(z.namelist())==len(f) and z.testzip() is None
 for k,v in f.items():assert sha(z.read('V111/'+k))==sha(v)
print(len(f),sha(Path(path).read_bytes()))
