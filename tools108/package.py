from pathlib import Path
import zipfile,hashlib,re
sha=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile('Batmobile-V107-Complete.zip') as z:
 f={i.split('/',1)[1]:z.read(i) for i in z.namelist() if not i.endswith('/')}
for l in f.pop('SHA256SUMS.txt').decode().splitlines():
 h,n=l.split('  ',1);assert sha(f[n])==h
for n in list(f):
 if n.startswith('tools107/') or n in ['STL/V107-shell.stl','CAD/V107.blend']:del f[n]
for n in ['STL/V108-shell.stl','CAD/V108.blend','Views/V108-sections.png','H2D-V108-Light.3mf']:
 f[n]=Path('out',Path(n).name).read_bytes()
for n in ['README.md','ACCESS.md','PRINT.md']:
 s=f[n].decode().replace('V107-shell','V108-shell').replace('V107.blend','V108.blend').replace('One V107 shell','One V108 shell').replace('V107 •','V108 •').replace('V91 exterior with revised cavity','Lightweight shell with V91 exterior')
 if n=='ACCESS.md':s=s.split('The widened pocket')[0]+'See LIGHT.md for the shell. The V107 chassis and hatch still apply.\n'
 if n=='PRINT.md':s=re.sub('3–4 perimeters.*?for the shell','3 perimeters and 8% gyroid for the shell',s)
 f[n]=s.replace('The supplied H2D drive plate','The H2D-PETG-V106 drive plate').replace('Start with ACCESS.md','Start with LIGHT.md and ACCESS.md').encode()
f['LIGHT.md']=Path('tools108/README.md').read_bytes()
f['Checks/V108.txt']=Path('tools108/results.txt').read_bytes()
for p in Path('tools108').glob('*.py'):
 if p.name not in ('review.py','gap.py'):f[str(p)]=p.read_bytes()
assert set('STL/'+x for x in re.findall(r'^\| ([^ ]+\.stl) ',f['README.md'].decode(),re.M))=={n for n in f if n.endswith('.stl')}
assert sum(n.endswith('.stl') for n in f)==17
f['SHA256SUMS.txt']=''.join(sha(v)+'  '+k+'\n' for k,v in sorted(f.items())).encode()
path='Batmobile-V108-Complete.zip'
with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
 for k,v in f.items():z.writestr('V108/'+k,v)
with zipfile.ZipFile(path) as z:
 assert len(z.namelist())==len(f) and z.testzip() is None
 for k,v in f.items():assert sha(z.read('V108/'+k))==sha(v)
print(len(f),sha(Path(path).read_bytes()))
