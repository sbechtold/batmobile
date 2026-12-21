"""Place released mesh parts in road coordinates. Run from repository root."""
from pathlib import Path
from zipfile import ZipFile
import numpy as np
import manifold3d as m
from scipy.spatial.transform import Rotation
D=Path('build/m92')
P=D/'parts'
P.mkdir(exist_ok=True,parents=True)
with ZipFile('print/h2d/Aligned-STLs.zip') as archive:
 for name in archive.namelist():
  if name.startswith(('Front-26mm/','Rear-30.25mm/')): archive.extract(name,D)
dtype=np.dtype('3f4,(3,3)f4,u2')
def emit(label,tri):
 data=np.zeros(len(tri),dtype)
 data['f1']=tri
 a,b,c=tri.transpose(1,0,2)
 n=np.cross(b-a,c-a)
 data['f0']=n/np.maximum(1e-20,np.linalg.norm(n,axis=1)[:,None])
 with (P/(label+'.stl')).open('wb') as f:
  f.write(bytes(80)+len(tri).to_bytes(4,'little'))
  data.tofile(f)
def part(label,path,at=(0,0,0),rot=(0,0,0)):
 tri=np.fromfile(str(path)+'.stl',dtype,offset=84)['f1']
 emit(label,tri@Rotation.from_euler('xyz',rot,degrees=True).as_matrix().T+at)
def solid(label,shape):
 mesh=shape.to_mesh()
 emit(label,mesh.vert_properties[mesh.tri_verts])
def screw(label,x,y,z,L,up=False):
 def cyl(rad,h):return m.Manifold.cylinder(h,rad,quality=32)
 obj=cyl(2,2)+cyl(1,L+.1).translate((0,0,-L))
 solid('M2-'+label,obj.rotate((180 if up else 0,0,0)).translate((x,y,z)))
part('plate','print/snap/chassis')
part('cover','print/snap/compound-cover-x1',(-57.5,0,17.35),(180,0,0))
part('gear10','print/wide10/compound-wide-10T',(-68.17,-4.801609756705,13),(0,90,0))
part('gear18','print/wide10/bi-cone-wide-18T',(-72.12,5.698390243295,13),(90,0,0))
solid('M2-locator',m.Manifold.cylinder(3,1,quality=32).translate((-72.12,3.84839,14)))
for x in (-62.85,-52.15):screw('cover'+str(x),x,-10.35,17.35,6)
for tag,x,z,cy,L,offset,folder in [('front',-72.12,13,13.2,76,26,'Front-26mm'),('rear',66.88,15.125,15,86,31,'Rear-30.25mm')]:
 part('shaft-'+tag,f'print/split/{tag}-axle-{L}-x1',(x,-L/2,z-2),(0,0,90))
 for s in (-1,1):
  k=tag+str(s)
  part('cap-'+k,'print/split/bearing-cap-x4',(x,s*cy-2.6,z),(-90,0,0))
  for dx in (-4.1,4.1):screw('cap'+k+str(dx),x+dx,s*cy,z+4,8)
  for name in ['Rim-PETG','Tire-TPU']:
   part(name+k,D/folder/name,(x,s*offset,z),(-90*s,0,0))
  bolt=m.Manifold.cylinder(2,2,quality=32)+m.Manifold.cylinder(6.1,1,quality=32).translate((0,0,-6))
  solid('M2-hub'+k,bolt.rotate((-90*s,0,0)).translate((x,s*(offset+13.7),z)))
for label in ['can','hub','pinion','flange']:
 part('motor-'+label,'cad/rev7/cleanup-v10/motor-'+label+'-visual',(0,0,3))
for i in range(2):
 for tag,h in [('motor',3),('battery',0)]:
  part('strap-'+tag+str(i),f'cad/rev6/out/{tag}-strap-{i}-assembly',(0,0,h))
part('strap-clip','cad/rev6/out/motor-strap-0-assembly',(-78,6,3),(0,0,180))
for s in (-1,1):
 for x in (-39,-15):screw(f'motor{x}-{s}',x,3+s*17,23.5,6)
 for x in (6,38):screw(f'bat{x}-{s}',x,s*17.1,18,6)
 for x in (-95,91):screw(f'body{x}-{s}',x,s*23,5.1,6,True)
solid('battery',m.Manifold.cube((51,26,17)).translate((-3.5,-13,6.5)))
solid('switch-envelope',m.Manifold.cube((20,6,6.5)).translate((70,-3,6.5)))
