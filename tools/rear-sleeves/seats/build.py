"""Run from the V174 ZIP directory with the Trial A data prepared. Python, NumPy, trimesh and manifold3d."""
from pathlib import Path
import math,hashlib,zipfile,numpy as np,trimesh as tm,manifold3d as m
P=Path(__file__).resolve().parent
trial=P.parent/'trial'
src=(trial/'build.py').read_text()
assert hashlib.sha256(src.encode()).hexdigest()=='6ce5a2269ac3a1d92498cfecd9ebcb5272c133e35546efa0f1ba1eaf6ca6182c'
exec(src[src.index('M=m.Manifold'):src.index('def save')])
exec((trial/'shell.py').read_text().split('for s in [-1,1]:')[0])
print('V174',hashlib.sha256(buf).hexdigest())
S=18.30
stub=hexbar(8,35,4)-zrod(0,S,-3,3,.825)-zrod(0,S,1.10,3,.825,2.725)
parts=[]
def add(name,t):
 a=t.to_mesh64()
 q=tm.Trimesh(a.vert_properties[:,:3],a.tri_verts)
 q.apply_translation(-q.bounds[0])
 assert q.is_volume and q.body_count==1
 parts.append((name,q))
 print(name,q.extents.round(3))
for i,c in enumerate([.65,.50,.35],1):
 # z = radius + c on the conical surface. Limit opening to protect the thrust face.
 blank=rod(12.87,30.60,2.95)+rod(16.10,16.53,3.45)
 tool=zrod(0,S,-4,4,1.15)+zrod(0,S,c+1,c+2,1,2)+zrod(0,S,c+1.999,5,2.04)
 t=blank-hexbar(12,31,4.30)-tool
 for j in range(i):
  t+=rod(28.8-1.15*j,29.35-1.15*j,3.32)-rod(28-1.15*j,30-1.15*j,2.85)
 check(t,stub,'stub')
 a=t.to_mesh64();tr=a.vert_properties[a.tri_verts,:3]
 flat=tr[np.all(abs(tr[:,:,1]-16.1)<1e-6,axis=1)]
 land=np.linalg.norm(np.cross(flat[:,1]-flat[:,0],flat[:,2]-flat[:,0]),axis=1).sum()/2
 assert abs(land-math.pi*(3.45**2-2.95**2))<.01
 add(str(i)+' ring - test only',t.rotate((-90,0,0)))
for i in range(3):add('Stub '+str(i+1),stub)
# Conditional bounds for an assembled screw, excluding test-only ID rings.
# Crown inset 0.15 to 0.25, head radius 1.875, length 5.88, shank radius 1.
for s in [-1,1]:
 for down in (False,True):
  wide=distance(p,16.15,19.46,s,down)-max(math.hypot(2.8,1.875),math.hypot(3.18,1))
  throat=distance(p,19.46,20.45,s,down)-math.sqrt(2.8**2+1.875**2-(19.46-S-.15)**2)
  assert min(wide,throat)>.12
  print('Side',s,'drop',down,'conditional radial margins',round(wide,4),round(throat,4))
import io,zipfile as Z,xml.etree.ElementTree as E
def put(z,k,v):z.writestr(Z.ZipInfo(k),v,compress_type=Z.ZIP_DEFLATED)
if parts:
 meshes=[q for _,q in parts]
 root=E.Element('model',unit='millimeter',xmlns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02')
 res=E.SubElement(root,'resources');build=E.SubElement(root,'build')
 for j,(name,w) in enumerate(parts,1):
  x=119+18*((j-1)%3)
  obj=E.SubElement(res,'object',id=str(j),type='model',name=name)
  m=E.SubElement(obj,'mesh');v=E.SubElement(m,'vertices');f=E.SubElement(m,'triangles')
  for a,c,d in w.vertices:E.SubElement(v,'vertex',x='%.10g'%a,y='%.10g'%c,z='%.10g'%d)
  for a,c,d in w.faces:E.SubElement(f,'triangle',v1=str(a),v2=str(c),v3=str(d))
  E.SubElement(build,'item',objectid=str(j),transform=f'1 0 0 0 1 0 0 0 1 {x} {150 if j<4 else 110} 0')
 buf=io.BytesIO()
 with Z.ZipFile(buf,'w') as z:
  put(z,'[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
  put(z,'_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
  put(z,'3D/3dmodel.model',E.tostring(root,encoding='utf-8',xml_declaration=True))
 data=buf.getvalue()
 model=E.fromstring(Z.ZipFile(io.BytesIO(data)).read('3D/3dmodel.model'))
 assert len(model[0])==len(model[1])==6
 for obj,w in zip(model[0],meshes):
  vv=np.array([[float(p.get(c)) for c in 'xyz'] for p in obj[0][0]])
  ff=np.array([[int(p.get(c)) for c in ['v1','v2','v3']] for p in obj[0][1]])
  a=tm.Trimesh(vv,ff)
  assert a.is_volume and a.body_count==1 and np.isclose(a.volume,w.volume) and abs(a.bounds[0,2])<1e-6 and a.extents[0]<20
 (P/'MR106ZZ-Seat-Test-D.3mf').write_bytes(data)
 print(hashlib.sha256(data).hexdigest())
