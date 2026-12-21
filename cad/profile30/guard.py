"""Locally roll back fairing near flagged triangles, preserve screw tip relief."""
import numpy as np,vtk
from vtk.util.numpy_support import vtk_to_numpy
from scipy.spatial import cKDTree
D='build/m30/'
r=vtk.vtkSTLReader();r.SetFileName(D+'net.stl');r.Update();m=r.GetOutput()
p=vtk_to_numpy(m.GetPoints().GetData());f=vtk_to_numpy(m.GetPolys().GetConnectivityArray()).reshape(-1,3)
a=np.load(D+'vertices.npy');a[:,2]+=3
bad=np.load(D+'contacts.npy').reshape(-1,3)+[0,0,3]
if len(bad):
 dist=cKDTree(bad).query(a,workers=4,distance_upper_bound=2.6)[0]
 w=np.clip((dist-1.2)/1.4,0,1)[:,None]
 p[:]=p+(a-p)*w
else:p[:]=a
# Apply tip allowance once, before subsequent iterations.
if len(__import__("sys").argv)==1:
 for xx in [-95,91]:
  for yy in [-23,23]:
   d=p[:,:2]-[xx,yy];r0=np.linalg.norm(d,axis=1)
   active=(r0<1.4)&(p[:,2]>9.71)&(p[:,2]<11.92)
   p[active,:2]=[xx,yy]+1.062*d[active]
def save(name):
 m.GetPoints().Modified();m.Modified()
 wr=vtk.vtkSTLWriter();wr.SetFileTypeToBinary();wr.SetInputData(m);wr.SetFileName(D+name);assert wr.Write()
save('shell.stl');p[:,2]-=3;np.save(D+'vertices.npy',p);np.save(D+'index.npy',f);save('Batmobile-V30-shell.stl')
