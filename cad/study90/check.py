import vtk,numpy as np
from vtk.util.numpy_support import vtk_to_numpy
r=vtk.vtkSTLReader()
r.SetFileName('Batmobile-V90-exterior-proof.stl')
r.Update()
m=r.GetOutput()
print('bounds',m.GetBounds(),'faces',m.GetNumberOfCells(),flush=True)
p=vtk_to_numpy(m.GetPoints().GetData())
t=vtk_to_numpy(m.GetPolys().GetOffsetsArray())
assert np.all(np.diff(t)==3)
f=vtk_to_numpy(m.GetPolys().GetConnectivityArray()).reshape(-1,3)
a,b,c=p[f].transpose(1,0,2).astype(float)
ar=np.linalg.norm(np.cross(b-a,c-a),axis=1)
vol=np.einsum('ij,ij->',a,np.cross(b,c))/6
print('volume mm3',vol,'degenerate',sum(ar==0),flush=True)
del a,b,c
k=len(p)
u=(f*k+np.roll(f,-1,axis=1)).ravel()
v=(np.roll(f,-1,axis=1)*k+f).ravel()
u.sort();v.sort()
print('repeated directed edges',sum(np.diff(u)==0),'mismatch',sum(u!=v),flush=True)
cc=vtk.vtkPolyDataConnectivityFilter()
cc.SetInputData(m)
cc.SetExtractionModeToAllRegions()
cc.Update()
print('regions',vtk_to_numpy(cc.GetRegionSizes())[:20])
assert vol>0 and ar.min()>0 and np.all(np.diff(u)>0) and np.array_equal(u,v) and cc.GetNumberOfExtractedRegions()==1
from scipy.spatial import cKDTree
dist,idx=cKDTree(p).query(p*[1,-1,1])
def keys(g):
 a,b,c=np.sort(g,axis=1).astype('int64').T
 return np.sort((a*k+b)*k+c)
assert dist.max()==0 and np.array_equal(keys(f),keys(idx[f]))
print('XZ mirror exact for vertices and triangles')
