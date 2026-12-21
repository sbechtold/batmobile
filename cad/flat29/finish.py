"""Weld submicron boolean remnants and retessellate collinear edges."""
import vtk,numpy as np
from vtk.util.numpy_support import vtk_to_numpy
from pathlib import Path
D=Path('build/m29')
r=vtk.vtkSTLReader();r.SetFileName(str(D/'shell.stl'));r.Update()
p=r.GetOutput()
pts=vtk_to_numpy(p.GetPoints().GetData())
f=vtk_to_numpy(p.GetPolys().GetConnectivityArray()).reshape(-1,3)
# Merge nearly coincident third vertices on multiply incident edges,
# then remove both sides of any resulting zero-volume doubled triangle.
e=vtk.vtkFeatureEdges();e.SetInputData(p);e.FeatureEdgesOff();e.ManifoldEdgesOff();e.Update()
for u,w in vtk_to_numpy(e.GetOutput().GetPoints().GetData()).reshape(-1,2,3):
 i=np.argmin(np.linalg.norm(pts-u,axis=1));j=np.argmin(np.linalg.norm(pts-w,axis=1))
 q=f[(f==i).any(1)&(f==j).any(1)]
 k=q[(q!=i)&(q!=j)]
 assert len(k)==4
 for idx,h in enumerate(k):
  for g in k[idx+1:]:
   if g!=h and np.linalg.norm(pts[g]-pts[h])<.0001:f[f==g]=h
f=f[(f!=np.roll(f,1,axis=1)).all(axis=1)]
_,ids,n=np.unique(np.sort(f,axis=1),axis=0,return_inverse=True,return_counts=True)
f=f[n[ids.ravel()]==1].copy()
# Flip the longest shared edge of a zero area triangle into its neighbor.
for it in range(8):
 a,b,c=pts[f].astype(float).transpose(1,0,2)
 bad=np.where(np.linalg.norm(np.cross(b-a,c-a),axis=1)==0)[0]
 print('collinear',len(bad),flush=True)
 if not len(bad):break
 near=np.flatnonzero(np.isin(f,f[bad]).sum(1)>=2)
 for i in bad:
  tri=f[i]
  v=pts[tri].astype(float)
  k=np.argmax(np.linalg.norm(v-np.roll(v,-1,0),axis=1))
  u,w,t=np.roll(tri,-k)
  if np.linalg.norm(np.cross(v[1]-v[0],v[2]-v[0])):continue
  j,=near[(near!=i)&(f[near]==u).any(1)&(f[near]==w).any(1)]
  d,=f[j][(f[j]!=u)&(f[j]!=w)]
  f[i]=[u,d,t];f[j]=[t,d,w]
assert len(bad)==0
from vtk.util.numpy_support import numpy_to_vtkIdTypeArray
cells=vtk.vtkCellArray()
cells.SetData(3,numpy_to_vtkIdTypeArray(f.ravel(),deep=True));p.SetPolys(cells)
p.Modified()
def save(path):
 wr=vtk.vtkSTLWriter();wr.SetFileTypeToBinary();wr.SetInputData(p);wr.SetFileName(str(D/path));assert wr.Write()
save('shell.stl')
pts[:,2]-=3
p.GetPoints().Modified();p.Modified()
save('Batmobile-V29-shell.stl')
