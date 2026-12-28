from pathlib import Path
import zipfile as Z, hashlib,io,numpy as np,trimesh as tm,xml.etree.ElementTree as E
P=Path(__file__).resolve().parent
sha=lambda x:hashlib.sha256(x).hexdigest()
kit=Path('Batmobile-V174-Complete.zip')
assert sha(kit.read_bytes())=='13e7a2d636323694696631e6cf6acbfb56a33862a99820a127d10e0604894797'
release=Z.ZipFile(kit)
files={}
def store(z,n,b):z.writestr(Z.ZipInfo(n),b,compress_type=Z.ZIP_DEFLATED)
gauge=(P.parent/'bench/MR106ZZ-Fit-Test.3mf').read_bytes()
assert sha(gauge)=='08ee56491d820b01a58b75d50774869ee26e15cd9258eb56a38b895536cad168'
files['01 Fit/MR106ZZ-Fit-Test.3mf']=gauge
def part(n):return (P/'parts'/(n+'.stl')).read_bytes()
for n in ('Axle','Bicone','SpringCap','DriveCap','Jig'):
 files['02 Individual STLs/1x '+n+'.stl']=part(n)
files['03 Only after bench test/1x Chassis.stl']=part('Chassis')
for name in release.namelist():
 if '/04 Drive/' in name and '14T' not in name or '/05 Wheels/A - Snap on/' in name and 'Front' not in name:
  files['04 Reuse or replace/'+name.split('/')[-1].replace('4x Concave','2x Concave')]=release.read(name)
for i,n in enumerate(('Sleeve5.90','Sleeve','Sleeve6.00')):
 label=['5.90','5.95','6.00'][i]
 files[f'02 Individual STLs/Sleeves choose one/2x Sleeve-{label}.stl']=part(n)
 model=E.Element('model',unit='millimeter',xmlns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02')
 res=E.SubElement(model,'resources');build=E.SubElement(model,'build')
 meshes=[]
 for j,(k,x,y) in enumerate([('Axle',109,119),('Jig',128,126),('SpringCap',128,178),('DriveCap',160,178),('Bicone',180,127),(n,180,151),(n,154,103)],1):
  w=tm.load(io.BytesIO(part(k)),file_type='stl')
  meshes.append(w)
  obj=E.SubElement(res,'object',id=str(j),type='model',name=k if k!=n else 'Sleeve '+label)
  mesh=E.SubElement(obj,'mesh')
  verts=E.SubElement(mesh,'vertices');faces=E.SubElement(mesh,'triangles')
  for u,v,h in w.vertices:E.SubElement(verts,'vertex',x='%.10g'%u,y='%.10g'%v,z='%.10g'%h)
  for a,b,c in w.faces:E.SubElement(faces,'triangle',v1=str(a),v2=str(b),v3=str(c))
  E.SubElement(build,'item',objectid=str(j),transform=f'1 0 0 0 1 0 0 0 1 {x} {y} 0')
 buf=io.BytesIO()
 with Z.ZipFile(buf,'w') as z:
  for k in ['[Content_Types].xml','_rels/.rels']:store(z,k,Z.ZipFile(io.BytesIO(gauge)).read(k))
  store(z,'3D/3dmodel.model',E.tostring(model,encoding='UTF-8',xml_declaration=True))
 read=E.fromstring(Z.ZipFile(io.BytesIO(buf.getvalue())).read('3D/3dmodel.model'))
 bounds=[]
 for obj,b,w in zip(read[0],read[1],meshes):
  v=np.array([[float(p.get(c)) for c in 'xyz'] for p in obj[0][0]])
  t=np.array([[int(p.get(c)) for c in ['v1','v2','v3']] for p in obj[0][1]])
  q=tm.Trimesh(v,t)
  assert q.is_volume and q.body_count==1 and np.isclose(q.volume,w.volume) and abs(q.bounds[0,2])<1e-5
  lo,hi=q.bounds+np.array(b.get('transform').split()[-3:],float)
  for a,c in bounds:assert np.any((lo>c+5)|(hi<a-5))
  bounds.append((lo,hi))
 assert len(bounds)==7
 files[f'02 H2D choose one/Rear-Trial-{label}.3mf']=buf.getvalue()
for n,b in files.items():
 if n.endswith('.stl'):assert tm.load(io.BytesIO(b),file_type='stl').is_volume,n
files['START-HERE.md']=(P/'START-HERE.md').read_bytes()
files['Checks.txt']=(P/'result.txt').read_bytes()
files['SHA256SUMS.txt']=''.join(sha(b)+'  '+n+'\n' for n,b in files.items()).encode()
dest=P/'MR106ZZ-Rear-Trial-A.zip'
with Z.ZipFile(dest,'w') as z:
 for n,b in files.items():store(z,n,b)
with Z.ZipFile(dest) as z:
 assert z.testzip() is None and set(z.namelist())==set(files)
 for n,b in files.items():assert z.read(n)==b
print(len(files),sha(dest.read_bytes()))
