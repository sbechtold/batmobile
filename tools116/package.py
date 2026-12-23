from pathlib import Path
import zipfile,hashlib
def sha(b):return hashlib.sha256(b).hexdigest()
for kind in ['STL','Full']:
 name='Batmobile-V116-'+kind+'-Kit'
 with zipfile.ZipFile(name.replace('116','115')+'.zip') as z:
  d={p.split('/',1)[1]:z.read(p) for p in z.namelist() if not p.endswith('/')}
 check='07 Guides/File checksums.sha256'
 for line in d.pop(check).decode().splitlines():
  h,p=line.split('  ',1)
  assert sha(d[p])==h
 old={p:sha(b) for p,b in d.items() if p.endswith('.stl')}
 shell='01 Body/1x Body shell.stl'
 d[shell]=Path('out/V116-shell.stl').read_bytes()
 if kind=='Full':
  for p,f in [('10 Engineering/CAD/Full car assembly.blend','V116.blend'),('08 H2D/1x Shell only.3mf','H2D-V116-Access.3mf'),('09 Pictures/Shell comparison.png','V116-underside.png'),('09 Pictures/Cavity sections.png','V116-sections.png')]:
   d[p]=Path('out',f).read_bytes()
  for f in Path('tools116').iterdir():
   if f.is_file():d['10 Engineering/Archive/'+str(f)]=f.read_bytes()
  d['10 Engineering/Source.txt']=b'V116 tools are in Archive/tools116. Base revision for V115 parts follows.\nhttps://github.com/sbechtold/batmobile/tree/892f72030c3c2ad7c232849a2e0884087e79dec8\n'
 p='00 START HERE.txt'
 d[p]=d[p].decode().replace('V115','V116',1).replace('UPGRADING FROM V113?', 'UPGRADING FROM V115?\nOnly 01 Body / 1x Body shell.stl changed. Reuse everything else.\n\nUPGRADING FROM V113?').encode()
 p='07 Guides/Build guide.txt'
 s=d[p].decode().replace('V115 BUILD','V116 BUILD').replace('V115 shell','V116 shell')
 s=s[:s.index('The middle insert')]+'''V116 smooths the front cavity behind the wheel well, the cockpit above the motor strap and the rear shoulder leading to the axle. Keep the same six insert locations. Only the shell changes from V115.

'''+s[s.index('For the H2D 0.4'):]
 d[p]=(s[:s.index('The shell solid')]+'''Estimated plastic before supports is 84.76 cm³ versus 84.95 for V115 at these settings. Confirm actual material and support access in your slicer. Physical removal and fit remain untested.

'''+s[s.index('Rim\n'):]).encode()
 d[check]=''.join(sha(b)+'  '+p+'\n' for p,b in sorted(d.items())).encode()
 with zipfile.ZipFile(name+'.zip','w',zipfile.ZIP_DEFLATED,compresslevel=2) as z:
  for p,b in sorted(d.items()):z.writestr(name+'/'+p,b)
 with zipfile.ZipFile(name+'.zip') as z:
  assert z.testzip() is None and all(z.read(name+'/'+p)==b for p,b in d.items())
  assert len(old)==23 and [p for p,h in old.items() if sha(d[p])!=h]==[shell]
  print(name,len(d),'verified')
