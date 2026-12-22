"""Reconstruct the V106 kit and reopen every member against its SHA256 manifest."""
import hashlib,lzma,zipfile,io,re,struct,sys
from pathlib import Path
root=Path('release')
files={p.relative_to(root).as_posix():p.read_bytes() for p in root.rglob('*') if p.is_file()}
shell='STL/Batmobile-V98-shell.stl'
files[shell]=lzma.decompress(files.pop(shell+'.xz'))
blend='CAD/Batmobile-V106-assembly.blend'
files[blend]=b''.join(files.pop(blend+f'.part{i:02d}') for i in range(3))
assert hashlib.sha256(files[shell]).hexdigest()=='667a4fa9598bb96108a4b958d7e4cbddac19ff4bc814bbe7c267ce3fa3708be3'
expected=set('STL/'+x for x in re.findall(r'^\| ([^ ]+\.stl) ',files['README.md'].decode(),re.M))
assert len(expected)==16 and expected=={x for x in files if x.endswith('.stl')}
for k in expected:
 d=files[k]
 assert len(d)==84+50*struct.unpack_from('<I',d,80)[0]
assert all(n in files for n in ['PRINT.md','SPRING.md','DRIVE.md','H2D-PETG-V106.3mf','Wheel-options/PRINT.md','Wheel-options/Aligned-STLs.zip',blend])
for k,d in files.items():
 if k.endswith(('.3mf','.zip')):
  with zipfile.ZipFile(io.BytesIO(d)) as z:
   assert z.testzip() is None
   if k.endswith('.3mf'):assert '3D/3dmodel.model' in z.namelist()
   else:assert sum(n.lower().endswith('.stl') for n in z.namelist())==6
sha=lambda d:hashlib.sha256(d).hexdigest()
mf='SHA256SUMS.txt'
manifest=''.join(sha(files[n])+'  '+n+'\n' for n in sorted(files) if n!=mf).encode()
if '--record' in sys.argv:(root/mf).write_bytes(manifest);files[mf]=manifest
assert manifest==files[mf]
target=Path('Batmobile-V106-Complete.zip')
with zipfile.ZipFile(target,'w') as z:
 for n in sorted(files):
  info=zipfile.ZipInfo('Batmobile-V106/'+n,(2026,12,22,0,0,0));info.external_attr=0o100644<<16
  z.writestr(info,files[n],compress_type=zipfile.ZIP_DEFLATED,compresslevel=6)
with zipfile.ZipFile(target) as z:
 assert len(z.namelist())==len(files)
 for n,d in files.items():assert sha(z.read('Batmobile-V106/'+n))==sha(d)
print('Verified',len(files),'files,',len(expected),'primary STLs.',target,sha(target.read_bytes()))
