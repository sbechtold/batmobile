from pathlib import Path
import hashlib,io,zipfile as Z,xml.etree.ElementTree as E
import numpy as np,trimesh as tm
from PIL import Image,ImageDraw,ImageFont
P=Path(__file__).resolve().parent
def put(z,k,v):z.writestr(Z.ZipInfo(k),v,compress_type=Z.ZIP_DEFLATED)
def sha(b):return hashlib.sha256(b).hexdigest()
files={n:(P/n).read_bytes() for n in ('README.md','checks.txt','Through-Screw-C.png')}
axle=(P/'out'/'Rear-axle-C.stl').read_bytes()
files['STL/Rear-axle-C.stl']=axle
for size in ('5.90','5.95','6.00'):
 n='Sleeve-C-'+size
 b=(P/'out'/(n+'.stl')).read_bytes()
 files['STL/'+n+'.stl']=b
 w=tm.load(io.BytesIO(b),file_type='stl')
 root=E.Element('model',unit='millimeter',xmlns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02')
 res=E.SubElement(root,'resources');build=E.SubElement(root,'build')
 meshes=[w,w,tm.load(io.BytesIO(axle),file_type='stl')]
 for j,x in enumerate([134,164,106],1):
  w=meshes[j-1]
  obj=E.SubElement(res,'object',id=str(j),type='model',name=n+' copy '+str(j) if j<3 else 'Rear-axle-C')
  m=E.SubElement(obj,'mesh');v=E.SubElement(m,'vertices');f=E.SubElement(m,'triangles')
  for a,c,d in w.vertices:E.SubElement(v,'vertex',x='%.10g'%a,y='%.10g'%c,z='%.10g'%d)
  for a,c,d in w.faces:E.SubElement(f,'triangle',v1=str(a),v2=str(c),v3=str(d))
  E.SubElement(build,'item',objectid=str(j),transform=f'1 0 0 0 1 0 0 0 1 {x} {130 if j<3 else 100} 0')
 buf=io.BytesIO()
 with Z.ZipFile(buf,'w') as z:
  put(z,'[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
  put(z,'_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
  put(z,'3D/3dmodel.model',E.tostring(root,encoding='utf-8',xml_declaration=True))
 data=buf.getvalue()
 model=E.fromstring(Z.ZipFile(io.BytesIO(data)).read('3D/3dmodel.model'))
 assert len(model[0])==len(model[1])==3
 for obj,w in zip(model[0],meshes):
  vv=np.array([[float(p.get(c)) for c in 'xyz'] for p in obj[0][0]])
  ff=np.array([[int(p.get(c)) for c in ['v1','v2','v3']] for p in obj[0][1]])
  a=tm.Trimesh(vv,ff)
  assert a.is_volume and a.body_count==1 and np.isclose(a.volume,w.volume) and abs(a.bounds[0,2])<1e-6 and a.extents[0]<20
 files['H2D/'+n+'.3mf']=data
files['SHA256SUMS.txt']=''.join(sha(b)+'  '+k+'\n' for k,b in files.items()).encode()
dest=P/'MR106ZZ-Through-Screw-C.zip'
with Z.ZipFile(dest,'w') as z:
 for n,b in files.items():put(z,n,b)
with Z.ZipFile(dest) as z:
 assert z.testzip() is None and set(z.namelist())==set(files)
 for n,b in files.items():assert z.read(n)==b
print(sha(dest.read_bytes()),len(files))
