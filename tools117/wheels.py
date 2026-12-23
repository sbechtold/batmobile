import sys
sys.path.insert(0,'tools107')
from build import *
import zipfile,io,re
from scipy.spatial import cKDTree
D=Path('release/Wheel-options');dst=Path('out117')/'Wheel-options';dst.mkdir(exist_ok=True)
a=t.load(O/'V117-rim-x4.stl')
src=zipfile.ZipFile(D/'Aligned-STLs.zip')
with zipfile.ZipFile(dst/'Aligned-STLs.zip','w',zipfile.ZIP_DEFLATED) as aligned:
 for folder in ['All-4-Wheels','Front-26mm','Rear-30.25mm']:
  k=folder+'/Tire-TPU.stl'
  tire=t.load(io.BytesIO(src.read(k)),file_type='stl')
  rim=t.util.concatenate([a.copy().apply_translation([*b.bounds.mean(0)[:2],0]) for b in tire.split()])
  old=t.load(io.BytesIO(src.read(folder+"/Rim-PETG.stl")),file_type="stl")
  d,i=cKDTree(old.vertices).query(rim.vertices);rim.vertices[d<.00002]=old.vertices[i[d<.00002]]
  def solid(m):return md.Manifold(md.Mesh64(np.round(m.vertices,5),np.asarray(m.faces,dtype="uint64")))
  assert rim.is_volume and abs((solid(tire)^solid(rim)).volume())<.001
  rim=t.load(io.BytesIO(rim.export(file_type='stl')),file_type='stl');rim.update_faces(rim.area_faces>0);assert rim.is_volume and rim.area_faces.min()>0
  aligned.writestr(folder+'/Rim-PETG.stl',rim.export(file_type='stl'));aligned.writestr(k,src.read(k))
  file=folder+'.3mf'
  with zipfile.ZipFile(D/file) as z,zipfile.ZipFile(dst/file,'w',zipfile.ZIP_DEFLATED) as w:
   for n in z.namelist():
    data=z.read(n)
    if n=='3D/3dmodel.model':
     sub='<vertices>'+''.join('<vertex x="%.10g" y="%.10g" z="%.10g"/>\n'%tuple(p) for p in rim.vertices)+'</vertices><triangles>'+''.join('<triangle v1="%d" v2="%d" v3="%d"/>\n'%tuple(q) for q in rim.faces)+'</triangles>'
     data=re.sub('<vertices>.*?</triangles>',sub,data.decode(),count=1,flags=re.S).encode()
    w.writestr(n,data)
  scene=t.load(dst/file)
  for obj in scene.geometry.values():assert obj.is_volume
  print(file,'verified',rim.body_count,'rim(s), tire unchanged, no nominal material overlap',flush=True)
 aligned.writestr('PRINT.md',src.read('PRINT.md'))
