from pathlib import Path
import zipfile,hashlib,re
o=Path('out')
with zipfile.ZipFile('Batmobile-V106-Complete.zip') as z:
 f={i.split('/',1)[1]:z.read(i) for i in z.namelist() if not i.endswith('/')}
sha=lambda b:hashlib.sha256(b).hexdigest()
for line in f.pop('SHA256SUMS.txt').decode().splitlines():
 h,n=line.split('  ',1);assert h==sha(f[n])
for p in ['CAD/Batmobile-V106-assembly.blend','CAD/chassis-bed.step','STL/Batmobile-V98-shell.stl','STL/chassis-bed.stl']: del f[p]
for p in o.glob('V107-*.stl'):f['STL/'+p.name]=p.read_bytes()
f['CAD/V107.blend']=(o/'V107.blend').read_bytes()
for p in o.glob('*.png'):f['Views/'+p.name]=p.read_bytes()
for p in Path('tools107').glob('*.py'):f['tools107/'+p.name]=p.read_bytes()
f['ACCESS.md']=Path('tools107/README.md').read_bytes()
for p in ['log','tests','surf']:f['Checks/'+p+'.txt']=Path(p).read_bytes()
assert b'End of intersection' in f['Checks/tests.txt']
assert all('chassis M2-' in l for l in Path('tests').read_text().splitlines() if 'Overlap' in l)
r=f['README.md'].decode().split('## Files and verification')[0].replace('Batmobile V106','Batmobile V107').replace('Start with','Start with ACCESS.md, then').replace('Batmobile-V98-shell.stl','V107-shell.stl').replace('chassis-bed.stl | 1 | V97','V107-hatch.stl | 1 | Battery access |\n| V107-chassis.stl | 1 | V107')
f['README.md']=(r+'\nViews contains the three inspection renders. CAD/V107.blend shows assembled positions. The supplied H2D drive plate applies to the four drive parts only.\n').encode()
p=f['PRINT.md'].decode().replace('V106 • Complete build with the V98 shell','V107 • Read ACCESS.md first').replace('Batmobile-V106-assembly','V107').replace('One V98 shell, one V97 chassis-bed','One V107 shell, one V107 chassis, one V107 hatch').replace('four M2×6 body screws (18','six M2×6 body screws, two M2×6 hatch screws (22').replace('Four M2 heat-set inserts about 3 long for shell only','Eight M2 heat-set inserts about 3 long, six in shell and two in chassis').replace('91, Y ±23','91, Y ±23, plus X21 at Y ±21').replace('Battery lies flat centered X −27.24 between stops.','Follow ACCESS.md for battery location and wiring.').replace('tighten four underside','tighten six body')
f['PRINT.md']=p.encode()
assert set('STL/'+x for x in re.findall(r'^\| ([^ ]+\.stl) ',r,re.M))=={n for n in f if n.endswith('.stl')}
assert sum(n.endswith('.stl') for n in f)==17
for n in ('Complete','Upgrade'):
 g=f.copy() if n=='Complete' else {k:v for k,v in f.items() if k.startswith(('STL/V107','Views/','ACCESS','Checks/'))}
 g['SHA256SUMS.txt']=''.join(sha(v)+'  '+k+'\n' for k,v in sorted(g.items())).encode()
 path='Batmobile-V107-'+n+'.zip'
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
  for k,v in g.items():z.writestr('V107/'+k,v)
 with zipfile.ZipFile(path) as z:
  assert len(z.namelist())==len(g) and z.testzip() is None
  for k,v in g.items():assert sha(z.read('V107/'+k))==sha(v)
 print(n,len(g),sha(Path(path).read_bytes()))
