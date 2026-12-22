"""Detect solid intersections in the actual transformed print meshes."""
import vtk,numpy as np,manifold3d as m,itertools
from pathlib import Path
from vtk.util.numpy_support import vtk_to_numpy
D=Path('.')
def load(p):
 r=vtk.vtkSTLReader();r.SetFileName(str(p));r.Update()
 mesh=r.GetOutput()
 v=vtk_to_numpy(mesh.GetPoints().GetData()).astype(float)
 f=vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape(-1,3).astype('uint64')
 a=m.Manifold(m.Mesh64(v,f))
 assert a.volume()>0,(p,a.status())
 return a
objs={p.stem:load(p) for p in sorted((D/'parts').glob('*.stl'))}
def check(a,b):
 A=np.array(a.bounding_box()).reshape(2,3)
 B=np.array(b.bounding_box()).reshape(2,3)
 if np.min(np.minimum(A[1],B[1])-np.maximum(A[0],B[0]))<.00001:return 0
 return (a^b).volume()
assert len(objs)==60
shell=next(v for k,v in objs.items() if k.startswith('Batmobile'))
for n in ['V102-compound-7T','V106-axle-14T']:
 a=objs[n]
 print(n,'gap to shell',shell.min_gap(a,8))
 assert shell.min_gap(a,8)>.5
 for k,b in objs.items():
  if k==n:continue
  v=check(a,b)
  if v>.0001:
   print(n,k,'intentional engagement',v)
   assert (n,k) in [('V102-compound-7T','motor-pinion'),('V106-axle-14T','M2-locator')]
print('No unexpected static intersections in V98 assembly')

print([n for n in objs if n.startswith('shaft')])
for n in ['cup-hub','cup-mount']:
 for k,b in objs.items():
  if n!=k:assert check(objs[n],b)<.0001,(n,k)
print('Cups clear, nominal')
# Circular rotational envelope of ring and hub. Both ends of travel and centered.
from build import rows
for offset in [-.20,0,.20]:
 pieces=[]
 for (y,r,t,*_),(Y,R,T,*_) in zip(rows,rows[1:]):
  pieces.append(m.Manifold.cylinder(Y-y,t,T,180).translate((0,0,y)))
 pieces.append(m.Manifold.cylinder(4.8,4.35,4.35,180).translate((0,0,5.7)))
 env=m.Manifold.batch_boolean(pieces,m.OpType.Add).rotate((90,0,0)).translate((66.88,4.801609756705+offset,15.125))
 for k in ['plate','cover','cap-rear1','cap-rear-1']:
  g=env.min_gap(objs[k],15)
  print(offset,k,'swept gap',round(g,4))
  assert g>1
