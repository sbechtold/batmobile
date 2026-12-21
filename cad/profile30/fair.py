"""Recover continuous skin normals after surface reconstruction."""
from scipy.spatial import cKDTree
import numpy as np,vtk
from vtk.util.numpy_support import vtk_to_numpy
D='build/m30/'
def read(name):
 r=vtk.vtkSTLReader();r.SetFileName(D+name);r.Update();return r.GetOutput()
src=read('styled.stl');m=read('net.stl')
n=vtk.vtkPolyDataNormals();n.SetInputData(src);n.SplittingOff();n.Update()
v=vtk_to_numpy(n.GetOutput().GetPoints().GetData());norm=vtk_to_numpy(n.GetOutput().GetPointData().GetNormals())
p=vtk_to_numpy(m.GetPoints().GetData());tree=cKDTree(v)
dist,idx=tree.query(p,workers=4)
mask=(p[:,2]>8.6)&(dist<.52)
d=((v[idx]-p)*norm[idx]).sum(1)
p[mask]+=norm[idx[mask]]*np.clip(d[mask,None],-.105,.105)*.94
t=vtk.vtkWindowedSincPolyDataFilter();t.SetInputData(m);t.NormalizeCoordinatesOn();t.SetPassBand(.09);t.SetNumberOfIterations(16);t.Update()
a=vtk_to_numpy(t.GetOutput().GetPoints().GetData())
use=(p[:,2]>3.3)&((abs(p[:,1])>29)|(p[:,2]>13))
p[use]=a[use]
f=vtk_to_numpy(m.GetPolys().GetConnectivityArray()).reshape(-1,3)
ids=np.flatnonzero(np.linalg.norm(p-[-96.4,-4.5,6.48],axis=1)<.85)
for i in range(4):
 for j in ids:p[j]=.6*p[j]+.4*p[f[(f==j).any(1)]].mean((0,1))
def save(name):
 m.GetPoints().Modified();m.Modified()
 wr=vtk.vtkSTLWriter();wr.SetFileTypeToBinary();wr.SetInputData(m);wr.SetFileName(D+name);assert wr.Write()
save('shell.stl');p[:,2]-=3;np.save(D+'vertices.npy',p);np.save(D+'index.npy',f);save('Batmobile-V30-shell.stl')
