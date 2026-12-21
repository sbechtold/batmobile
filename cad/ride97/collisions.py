"""Detect solid intersections in the actual transformed print meshes."""
import vtk,numpy as np,manifold3d as m,itertools
from pathlib import Path
from vtk.util.numpy_support import vtk_to_numpy
D=Path('build/m97')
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
unexpected=[]
for i,j in itertools.combinations(objs,2):
 vol=check(objs[i],objs[j])
 if vol>.0001:print(i,j,round(vol,5),flush=True)
 if vol>.0001:
  allowed=((i.startswith(('M2-cap','M2-bat','M2-motor','M2-cover')) and j=='plate' and vol<4.05) or
           (i.startswith('M2-hub') and j.startswith('shaft') and vol<4.4) or
           (i,j) in [('M2-locator','gear18'),('gear10','motor-pinion'),('motor-flange','motor-hub')])
  if not allowed:unexpected.append((i,j,vol))
print('unexpected',unexpected)
assert not unexpected
