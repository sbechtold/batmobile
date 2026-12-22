"""Detect solid intersections in the actual transformed print meshes."""
import vtk,numpy as np,manifold3d as m,itertools
from pathlib import Path
from vtk.util.numpy_support import vtk_to_numpy
D=Path('build/m101')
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
assert len(objs)==57
shell=load('v98/Batmobile-V98-shell.stl').translate((0,0,5))
for n in ['V101-compound-7T','V101-axle-14T']:
 a=objs[n]
 print(n,'gap to shell',shell.min_gap(a,8))
 assert shell.min_gap(a,8)>.5
 for k,b in objs.items():
  if k==n:continue
  v=check(a,b)
  if v>.0001:
   print(n,k,'intentional engagement',v)
   assert (n,k) in [('V101-compound-7T','motor-pinion'),('V101-axle-14T','M2-locator')]
print('No unexpected static intersections in V98 assembly')
