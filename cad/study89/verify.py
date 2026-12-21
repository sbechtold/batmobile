import numpy as np
from scipy.spatial import cKDTree
import vtk
from vtk.util.numpy_support import vtk_to_numpy
r=vtk.vtkSTLReader()
def load(path):
 r.SetFileName(path)
 r.Update()
 return vtk_to_numpy(r.GetOutput().GetPoints().GetData()).copy()
p=load('../m88/Batmobile-V88-exterior-proof.stl')
q=load('Batmobile-V89-exterior-proof.stl')
tree=cKDTree(q)
x,y,z=p.T
for name,mask in [('fins',(x>48)&(abs(y)>23)&(z>20)),('floor',z<.1),('wheel lips',((np.hypot(x+72.125,z-9.5)<17.5)|(np.hypot(x-66.875,z-11.625)<20))&(abs(y)>30))]:
 d=tree.query(p[mask])[0]
 print(name,len(d),'max original vertex distance mm',d.max())
 assert d.max()==0
a=np.load('patch.npz')['p']
b=np.load('vertices.npy')
delta=b-a
print('max displacement XYZ in mm',np.max(abs(delta),axis=0))
print('bounds change mm',np.r_[q.min(0)-p.min(0),q.max(0)-p.max(0)])
