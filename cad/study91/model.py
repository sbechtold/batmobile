"""V91 local surface fairing in print coordinates, dimensions in mm."""
import numpy as np,vtk
from scipy.sparse import coo_matrix
from scipy.spatial import cKDTree
from vtk.util.numpy_support import vtk_to_numpy
def ramp(t):
 t=np.clip(t,0,1)
 return t*t*(3-2*t)
def band(t,a,b,r):return ramp(np.minimum(t-a,b-t)/r)
def zones(p):
 x,y,z=p.T
 y=abs(y)
 # Lock the diagonal slot lips as well as their recessed floors.
 d=np.minimum.reduce([abs(x+.44*z-c) for c in (-97.5,-93.7,-89.8)])
 slots=(d<1.48)&(z>5.35)&(z<17.45)
 front=band(x,-111,-81,4)*band(z,1.3,23,3)*ramp((y-30)/5)
 front*=1-band(z,5.05,17.75,.3)*ramp((1.94-d)/.46)
 front[slots]=0
 front*=ramp((np.hypot(x+71.94,np.maximum(z-10.5,0))-15.65)/1.6)
 rear=band(x,35.5,103,5)*band(z,.7,32,4)*ramp((y-41)/4)
 # Leave the beltline, fin roots, side grille and wheel throat fixed.
 rear*=1-band(x,30,40,2)*ramp((20-z)/2)
 rear*=ramp((np.hypot(x-66.875,np.maximum(z-11.55,0))-17.1)/1.45)
 rear*=ramp((48.46432-y)/.16)
 # Keep engraved panel borders and scoop. Only touch the side glass,
 # roof skin and apron outside the lower seal.
 u=np.where(x<6,np.hypot(np.maximum(5-x,0),np.maximum(y-7.55,0))-12,y-19.55)
 l=np.where(x<6,np.hypot(np.maximum(5.65-x,0),np.maximum(y-10.7,0))-12,y-22.7)
 cabin=band(x,-9,25,5)*band(y,3,31,4)*band(z,27,44,3)
 cabin*=ramp((abs(u)-.59)/.53)*ramp((abs(l)-.59)/.53)
 return front,rear,cabin
r=vtk.vtkSTLReader()
r.SetFileName('../m90/Batmobile-V90-exterior-proof.stl')
r.Update()
mesh=r.GetOutput()
points=vtk_to_numpy(mesh.GetPoints().GetData())
p=points.astype(float)
f=vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape(-1,3)
front,rear,cabin=zones(p)
w=front+rear+cabin*.43
ids=np.flatnonzero((w>0)&(p[:,1]>0))
mirror=cKDTree(p).query(p[ids]*[1,-1,1])[1]
a=f.ravel();b=np.roll(f,1,axis=1).ravel()
A=coo_matrix((1/np.maximum(.16,np.linalg.norm(p[a]-p[b],axis=1)),(a,b)),shape=(len(p),len(p))).tocsr()[ids]
n=A.sum(axis=1).A
q=p.copy()
 # Short tangential steps retain unevenly sampled feature boundaries.
rate=.43*w[ids,None]*np.minimum(1,n/7)
for i in range(24):
 q[ids]+=rate*(A@q/n-q[ids])
# Align the window return along its length without rounding across the seal.
from scipy.ndimage import gaussian_filter1d,map_coordinates
loc=vtk.vtkStaticCellLocator();loc.SetDataSet(mesh);loc.BuildLocator()
h=np.zeros((151,44))
t=vtk.mutable(0.);sub=vtk.mutable(0);cell=vtk.mutable(0);hit=[0.]*3
for i,j in np.ndindex(h.shape):
 x=i/5-6;z=j/5+32
 if not loc.IntersectWithLine((x,26,z),(x,0,z),1e-7,t,hit,[0.]*3,sub,cell): hit[1]=19.5
 h[i,j]=hit[1]
x,y,z=q[ids].T
wt=band(x,-3,22,5)*band(z,33.5,38.7,1.3)*band(y,20.15,21.85,.33)*cabin[ids]
delta=gaussian_filter1d(h,9,axis=0)-h
q[ids,1]+=wt*np.clip(map_coordinates(delta,[(x+6)*5,(z-32)*5],order=1),-.14,.14)
q[mirror]=q[ids]*[1,-1,1]
points[:]=q
mesh.GetPoints().Modified()
for name,g in zip(('front','rear','cockpit'),(front,rear,cabin)):
 j=g>0
 print(name,j.sum(),'peak motion mm',np.linalg.norm(q[j]-p[j],axis=1).max())
out=vtk.vtkSTLWriter()
out.SetInputData(mesh)
out.SetFileTypeToBinary()
out.SetFileName('Batmobile-V91-exterior-proof.stl')
out.Write()
