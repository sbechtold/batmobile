"""Run beside V102 gear STLs and V105 seat STL. Four-part retrofit only."""
from pathlib import Path
from struct import iter_unpack,pack
from collections import Counter
from zipfile import ZipFile,ZIP_DEFLATED
import xml.etree.ElementTree as E
import hashlib
name='V102-V105-rear-drive'
def read(data):
 return [tuple(t[i:i+3] for i in (3,6,9)) for t in iter_unpack('<12fH',data[84:])]
def check(f):
 e=Counter((a,b) for t in f for a,b in zip(t,t[1:]+t[:1]))
 assert all(n==1 and e[b,a]==1 for (a,b),n in e.items())
 verts={a for a,b in e}
 adj={a:[] for a in verts}
 for a,b in e:adj[a].append(b)
 count=0
 while verts:
  count+=1
  q=[verts.pop()]
  while q:
   for b in adj[q.pop()]:
    if b in verts:verts.remove(b);q.append(b)
 return count
model=E.Element('model',unit='millimeter',xmlns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02')
res=E.SubElement(model,'resources')
build=E.SubElement(model,'build')
allf=[]
for i,(part,x,y) in enumerate([('V102-compound-7T',115,115),('V102-axle-14T',143,115),('V105-spring-seat',115,140),('V105-spring-seat',143,140)],1):
 raw=Path(part+'.stl').read_bytes()
 print(part,hashlib.sha256(raw).hexdigest())
 faces=read(raw)
 z=min(p[2] for t in faces for p in t)
 assert abs(z)<1e-5 and check(faces)==1
 obj=E.SubElement(res,'object',id=str(i),type='model',name=part+' #'+str(i))
 mesh=E.SubElement(obj,'mesh')
 vs=E.SubElement(mesh,'vertices')
 ts=E.SubElement(mesh,'triangles')
 ids={}
 for t in faces:
  for p in t:
   if p not in ids:
    ids[p]=str(len(ids))
    E.SubElement(vs,'vertex',x=str(p[0]),y=str(p[1]),z=str(p[2]-z))
  E.SubElement(ts,'triangle',v1=ids[t[0]],v2=ids[t[1]],v3=ids[t[2]])
  allf.append([(a+x-129,b+y-127,c-z) for a,b,c in t])
 assert max(max(abs(a),abs(b)) for a,b,c in ids)<7
 E.SubElement(build,'item',objectid=str(i),transform=f'1 0 0 0 1 0 0 0 1 {x} {y} 0')
with ZipFile(name+'.3mf','w',ZIP_DEFLATED) as f:
 f.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
 f.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
 f.writestr('3D/3dmodel.model',E.tostring(model,encoding='utf-8',xml_declaration=True))
with ZipFile(name+'.3mf') as f:
 assert not f.testzip()
 root=E.fromstring(f.read('3D/3dmodel.model'))
 assert len(root[0])==len(root[1])==4
 for o in root[0]:
  v=[tuple(float(p.get(k)) for k in 'xyz') for p in o[0][0]]
  assert min(p[2] for p in v)==0 and check([tuple(v[int(t.get(k))] for k in ('v1','v2','v3')) for t in o[0][1]])==1
stl=Path(name+'.stl')
stl.write_bytes(bytes(80)+pack('<I',len(allf))+b''.join(pack('<12fH',0,0,0,*a,*b,*c,0) for a,b,c in allf))
assert check(read(stl.read_bytes()))==4
for ext in ['.3mf','.stl']:print(name+ext,hashlib.sha256(Path(name+ext).read_bytes()).hexdigest())
