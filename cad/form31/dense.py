"""Conforming bisection of the upper panels before forming reveals."""
import vtk,numpy as np
from vtk.util.numpy_support import vtk_to_numpy,numpy_to_vtk,numpy_to_vtkIdTypeArray
D='build/m31/'
r=vtk.vtkSTLReader();r.SetFileName('build/m30/shell.stl');r.Update();mesh=r.GetOutput()
p=vtk_to_numpy(mesh.GetPoints().GetData())
f=vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape(-1,3)
area=(p[:,2]>28)&(p[:,0]<38)
m=area[f].any(1)
rest=f[~m];f=f[m]
for _ in range(24):
 edges=np.stack((f,np.roll(f,-1,axis=1)),axis=-1)
 lo,hi=np.sort(edges,axis=-1).transpose(2,0,1)
 a,b=p[lo],p[hi]
 ok=(np.minimum(a[:,:,2],b[:,:,2])>28)&(np.maximum(a[:,:,0],b[:,:,0])<35)&(np.minimum(a[:,:,0],b[:,:,0])>-99)
 l=np.linalg.norm(a-b,axis=2)*ok
 k=np.argmax(l,axis=1);i=np.arange(len(f))
 keys=lo*10000000+hi;longest=keys[i,k]
 ids,n=np.unique(longest[l.max(1)>.46],return_counts=True)
 ids=ids[n==2]
 if not len(ids):break
 m=np.isin(longest,ids)
 h=np.searchsorted(ids,longest[m])+len(p)
 p=np.vstack([p,(p[ids//10000000]+p[ids%10000000])/2])
 u,v,w=f[i[m,None],(k[m,None]+np.arange(3))%3].T
 f=np.vstack((f[~m],np.column_stack((u,h,w)),np.column_stack((h,v,w))))
print('Refined vertices',len(p))
mesh.GetPoints().SetData(numpy_to_vtk(p,deep=True));cells=vtk.vtkCellArray()
cells.SetData(3,numpy_to_vtkIdTypeArray(np.vstack((rest,f)).ravel(),deep=True));mesh.SetPolys(cells)
wr=vtk.vtkSTLWriter();wr.SetFileTypeToBinary();wr.SetInputData(mesh);wr.SetFileName(D+'sub.stl');assert wr.Write()
