import numpy as np,vtk,sys
from vtk.util.numpy_support import vtk_to_numpy
def sample(r):
 r.Update()
 mesh=r.GetOutput()
 loc=vtk.vtkStaticCellLocator()
 loc.SetDataSet(mesh)
 loc.BuildLocator()
 def top(x,y):
  p=[0.]*3
  loc.IntersectWithLine((x,y,70),(x,y,0),1e-6,vtk.reference(0.),p,[0.]*3,vtk.reference(0),vtk.reference(0))
  return p[2]
 return top
obj=vtk.vtkOBJReader()
obj.SetFileName(sys.argv[1])
obj.Update()
v=vtk_to_numpy(obj.GetOutput().GetPoints().GetData())
k=139/4.072826
v[:]=np.column_stack([-72.12+(2.2-v[:,2])*k,v[:,0]*k,(v[:,1]+.006674)*k])
v43=vtk.vtkSTLReader()
v43.SetFileName('build/m43/shell.stl')
a,b=sample(obj),sample(v43)
for x in range(-30,71,5):
 print(x,*[' '.join(str(round(f(x,y),1)) for y in (0,10,16,20,23,26,30)) for f in [a,b]],sep=' | ')
from scipy.ndimage import gaussian_filter,map_coordinates
from pathlib import Path
D=Path('build/m44')
xx=np.arange(-36,71,.35)
yy=np.arange(0,31,.35)
h=np.array([[a(x,y) for y in yy] for x in xx])
h=gaussian_filter(h,1.5)
# Keep the true intake recess and overhanging surfaces on the V43 patch.
m=v43.GetOutput()
pts=vtk_to_numpy(m.GetPoints().GetData())
idx=vtk_to_numpy(m.GetPolys().GetConnectivityArray()).reshape(-1,3)
x,y,z=pts.T
keep=(x>-34)&(x<68)&(abs(y)<28)&(z>28)
faces=idx[keep[idx].all(axis=1)]
ids,rev=np.unique(faces.reshape(-1),return_inverse=True)
patch=pts[ids].copy()
x,y,z=patch.T
def ramp(u):
 u=np.clip(u,0,1)
 return u*u*(3-2*u)
edge=27.6-6*ramp((x-25)/27)
weight=ramp((x+33-.012*y*y)/12)*ramp((65-x)/23)*ramp((edge-abs(y))/5.6)
target=map_coordinates(h,[(x+36)/.35,abs(y)/.35],order=1,mode='nearest')
z[:]=weight*z+(1-weight)*(target+.08)-1.2*ramp((.18-weight)/.18)
np.savez(D/'canopy.npz',verts=patch,faces=rev.reshape(-1,3))
