"""V32. Work on the shell in road coordinates, before translating for slicing."""
from pathlib import Path
import vtk,numpy as np
from scipy.sparse import csr_matrix,diags
from vtk.util.numpy_support import vtk_to_numpy
D=Path('build/m32')
r=vtk.vtkSTLReader();r.SetFileName('build/m31/shell.stl');r.Update()
mesh=r.GetOutput();p=vtk_to_numpy(mesh.GetPoints().GetData());f=vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape(-1,3)
def smooth(u):
 u=np.clip(u,0,1);return u*u*(3-2*u)
def ramp(t,a,b):return smooth((t-a)/(b-a))
def band(t,a,b,w):return ramp(t,a,a+w)*ramp(t,b,b-w)
def bell(t,w):return np.exp(-(t/w)**2)
x,y,z=p.astype(float).T;y=abs(y)
# Select exterior, protect all hardware and bottom datum faces.
outer=np.maximum(ramp(y,26,31),ramp(z,32,38))
outer*=ramp(z,3.3,7.2)
for xx,zz,rr in [(-72.12,13,14.25),(66.88,15.125,16.35)]:
 d=np.hypot(x-xx,np.maximum(0,z-zz))-rr
 outer*=1-ramp(d,1.8,-.25)*ramp(y,39 if xx<0 else 44,34 if xx<0 else 39)
# Isolate service panels, lamp wells, machinery, vents and fin scallops.
keep=np.maximum.reduce([
 band(x,-50,42,5)*ramp(z,31,24)*ramp(y,26,30),
 band(x,-121,-88,6)*ramp(z,19,12),
 ramp(x,-90,-103)*ramp(y,21,14),
 band(x,-68,-19,4)*band(y,17,38,4)*ramp(z,30,33),
 band(x,68,96,4)*ramp(y,20,16),
 ramp(x,94,103),band(x,20,38,5)*ramp(y,21,15)*ramp(z,47,50),
 ramp(x,65,88)*ramp(z,36,46)*ramp(y,23,30)])
weight=outer*(1-.98*keep)
# Length-weighted surface diffusion. Pair positive and reverse steps
# to attenuate sampling noise while retaining long-wavelength curvature.
i=f.ravel();j=np.roll(f,1,axis=1).ravel()
dist=np.linalg.norm(p[i]-p[j],axis=1)
A=csr_matrix((1/np.maximum(.12,dist),(i,j)),shape=(len(p),len(p)))
A=diags(1/np.asarray(A.sum(1)).ravel())@A
def flow(w,n,reverse):
 L=diags(w)@(A-diags(np.ones(len(p))))
 q=p.astype(float)
 for k in range(n):
  q+=.58*(L@q)
  if reverse:q-=reverse*(L@q)
 p[:]=q
flow(outer,9,.59)
flow(weight,65,.385)
np.save(D/'fair.npy',p)
exec(Path(__file__).with_name('save.py').read_text())
