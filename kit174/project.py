from pathlib import Path
import zipfile as z,numpy as np
src=z.ZipFile(next(Path("kit123").glob("*/08*/1x*Shell*")))
p='out/V174-shell.3mf'
t=np.memmap('out/V174-shell.stl',dtype='u1',mode='r',offset=84).reshape(-1,50)[:,12:48].copy().view('<f4').reshape(-1,3)
v,f=np.unique(t,axis=0,return_inverse=True);f=f.reshape(-1,3)
assert np.array_equal(v[f].reshape(-1,3),t)
name='3D/Objects/object_1.model'
with z.ZipFile(p,'w',z.ZIP_DEFLATED,compresslevel=4) as out:
 for path in src.namelist():
  if path!=name:out.writestr(path,src.read(path).replace(b'V116-shell',b'V174-shell').replace(b'face_count="696000"',b'face_count="%d"'%len(f)))
 with out.open(name,'w') as stream:
  stream.write(src.open(name).read(4096).split(b'<vertices>')[0]+b'<vertices>\n')
  def rows(a,fmt):
   for i in range(0,len(a),30000):stream.write(b''.join(fmt%tuple(q) for q in a[i:i+30000]))
  rows(v,b'<vertex x="%.9g" y="%.9g" z="%.9g"/>\n')
  stream.write(b'</vertices><triangles>\n')
  rows(f,b'<triangle v1="%d" v2="%d" v3="%d"/>\n')
  stream.write(b'</triangles></mesh></object></resources></model>')
with z.ZipFile(p) as a:
 assert a.testzip() is None
 with a.open(name) as o:
  while b"<vertices>" not in o.readline():pass
  for data in [v,f]:
   for i in range(0,len(data),12000):
    q=np.array([o.readline().split(b'"')[1::2] for _ in data[i:i+12000]],dtype=data.dtype)
    assert np.array_equal(q,data[i:i+12000])
   o.readline()
print('H2D V174 shell matches STL',len(v),len(f))
