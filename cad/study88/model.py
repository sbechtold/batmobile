import numpy as np,vtk
from vtk.util.numpy_support import vtk_to_numpy
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
r=vtk.vtkSTLReader()
r.SetFileName('../m87/Batmobile-V87-exterior-proof.stl')
r.Update()
m=r.GetOutput()
p=vtk_to_numpy(m.GetPoints().GetData())
f=vtk_to_numpy(m.GetPolys().GetConnectivityArray()).reshape(-1,3)
orig=p.copy()
x,y,z=p.T.astype(float)
def ease(t):
 t=np.clip(t,0,1)
 return t*t*(3-2*t)
w=ease((x-78)/12)*ease((abs(y)-24)/5)*ease((z-18)/5)*ease((32.4-z)/3.1)*ease((np.hypot(x-66.875,z-11.6)-22)/4)
idx=np.where(w>0)[0]
tri=f[(w[f]>0).any(axis=1)]
ids,tf=np.unique(tri.ravel(),return_inverse=True)
tf=tf.reshape(-1,3)
v=p[ids].astype(float)
v[:,1]=abs(v[:,1])
for it in range(14):
 a,b,c=v[tf].transpose(1,0,2)
 area=np.linalg.norm(np.cross(b-a,c-a),axis=1)
 i,j,k=tf.T
 ii=np.r_[i,j,k];jj=np.r_[j,k,i];kk=np.r_[k,i,j]
 cot=np.einsum('ij,ij->i',v[ii]-v[kk],v[jj]-v[kk])/np.tile(area,3)
 L=coo_matrix((cot,(ii,jj)),shape=(len(v),len(v))).tocsr()
 L=L+L.T
 from scipy.sparse import diags
 L=diags(np.asarray(L.sum(axis=1)).ravel())-L
 mass=np.bincount(ii,weights=np.tile(area,3))/3
 A=diags(.52*w[ids]/mass)@L+diags(np.ones(len(v)))
 v=spsolve(A.tocsc(),v)
v[:,1]*=np.sign(y[ids])
p[ids]=v
assert np.array_equal(orig[w==0],p[w==0])
print("fixed",sum(w==0),"of",len(w),"max displacement",np.linalg.norm(p-orig,axis=1).max())
m.GetPoints().Modified()
out=vtk.vtkSTLWriter()
out.SetInputData(m)
out.SetFileTypeToBinary()
out.SetFileName('Batmobile-V88-exterior-proof.stl')
out.Write()
