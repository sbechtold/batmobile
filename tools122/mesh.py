import sys,io,zipfile,re
sys.path.insert(0,'tools107')
from build import *
dest=Path('out122')
src=Path('out118/Wheel-options')
z=zipfile.ZipFile(src/'Aligned-STLs.zip')
def load(b):return t.load(io.BytesIO(b),file_type='stl')
def mesh(s):
 m=s.to_mesh64()
 return t.Trimesh(m.vert_properties[:,:3],m.tri_verts,process=False)
def make():
 for name,folder in [('front','Front-26mm'),('rear','Rear-30.25mm')]:
  skin=t.load(dest/(name+'-skin.stl'))
  print('skin',skin.is_volume,skin.bounds,flush=True)
  for tag,old in [('snap',t.load(D/(name+'-tire.stl'))),('aligned',load(z.read(folder+'/Tire-TPU.stl')))]:
   a=M(old);s=((a^cyl(0,0,-1,18,10.065))+M(skin)).simplify(.00001)
   p=dest/('V122-'+name+'-'+tag+'.stl')
   mesh(s).export(p);b=t.load(p)
   print(name,tag,b.is_volume,b.body_count,b.area_faces.min(),b.volume,b.bounds,flush=True)
   assert b.is_volume and b.body_count==1 and b.area_faces.min()>0
   assert np.allclose(b.bounds,old.bounds+[[0,0,0],[0,0,.72]],atol=.003)
   assert abs((((s-a)+(a-s))^cyl(0,0,-1,18,10)).volume())<.0001
if __name__=='__main__':make()
