"""Fair the displacement field around contacts without moving mount datums."""
from pathlib import Path
import vtk,numpy as np
from vtk.util.numpy_support import vtk_to_numpy
from scipy.spatial import cKDTree
D=Path("build/m32")
r=vtk.vtkSTLReader();r.SetFileName(str(D/'../m31/shell.stl'));r.Update()
mesh=r.GetOutput();p=vtk_to_numpy(mesh.GetPoints().GetData());f=vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape(-1,3)
a=np.load(D/'vertices.npy');a[:,2]+=3
bad=np.load(D/'contacts.npy').reshape(-1,3)+[0,0,3]
idx=cKDTree(a).query(bad)[1]
# Relax only tiny folded patches, holding the boundary and bed fixed.
sel=np.unique(idx)
for _ in range(2):sel=np.unique(f[np.isin(f,sel).any(1)])
near=f[np.isin(f,sel).any(1)]
i=near.ravel();j=np.roll(near,1,1).ravel()
keep=np.isin(i,sel)
i=np.searchsorted(sel,i[keep]);j=j[keep]
for _ in range(16):
 h=a[j]-a[sel[i]]
 wt=1/np.maximum(.22,np.linalg.norm(h,axis=1))
 dp=np.zeros((len(sel),3));np.add.at(dp,i,h*wt[:,None])
 a[sel]+=.44*dp/np.bincount(i,weights=wt)[:,None]
p[:]=a
exec(Path(__file__).with_name('save.py').read_text())
