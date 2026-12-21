"""Rear shoulders and swept membrane, adapted from cad/wing36/body.cpp."""
import numpy as np, vtk,sys
from scipy.interpolate import CubicSpline
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy
from pathlib import Path
def ease(t):
 t=np.clip(t,0,1)
 return t*t*(3-2*t)
def union(a,b,k):
 return np.minimum(a,b)-np.maximum(k-np.abs(a-b),0)**2/(4*k)
def join(a,b,k):
 return -union(-a,-b,k)
def curve(p):
 return CubicSpline(*np.array(p).T,bc_type='natural')
crest=curve([(28,36),(42,40),(55,45.4),(81,50.6),(102,51.7),(113,51.6),(118,51),(122,50)])
shoulder=curve([(28,29),(40,33),(55,38.5),(67,40.2),(78,39),(90,34),(98,28),(105,20),(110,10),(122,0)])
step=.24
X,Y,Z=[np.arange(a,b,step) for a,b in [(26,123),(10,53),(0,60)]]
y=Y[:,None]
z=Z[None,:]
field=np.empty((len(X),len(Y),len(Z)),'f')
from scipy.ndimage import gaussian_filter
h=np.load(Path(sys.argv[1])/"deck.npy")
h[:,54:]=h[:,53:54]
h=gaussian_filter(np.maximum(h,14),2.0)
for i,x in enumerate(X):
 # Domed rear quarter. Outer flank rolls into the arch before the rib roots.
 top=shoulder(x)-.042*(y-33)**2
 side=y-46.9+.0075*np.maximum(0,z-17)**2+.012*max(x-88,0)**2+.021*np.maximum(0,13-z)**2+6.8*ease((59-x)/19)
 d=join(side,z-top,6.6)
 d=join(d,16.8-y+.009*np.maximum(z-22,0)**2+13*ease((27-z)/14),9)
 d=join(d,x-105.3+.022*(y-37)**2+7*ease((33-y)/13),5)
 d=join(d,38-x+.022*(y-32)**2,9)
 d=join(d,3.64-z,5)
 d=join(d,np.minimum(y-30.4,18.38-np.hypot(x-66.88,np.maximum(0,z-15.125))),1.4)
 u=crest(x)-z
 fan=np.clip((x-61)/53,0,1)
 span=ease((x-28)/81)
 fy=24.4+span*15.1+5.3*ease((x-97)/20)-(.31+.025*span)*u
 phase=(u-1.5)/7.3
 notch=3.8*(np.sqrt(abs(np.sin(np.pi*phase))+.047)-.2168)
 end=117.55-.391*(u-1.5)-notch
 width=1.49+.047*np.maximum(u,0)
 for n in range(4):
  path=1.5+7.3*n*(.22+.78*fan)+1.9*(1-fan)
  taper=ease((x-61-4*n)/(50-6*n))
  width=width+(1.36 if n==0 else 1.47)*np.sqrt(taper)*np.exp(-((u-path)/(.28+1.5*taper))**2)
 blade=join(abs(y-fy)-width,-u,1.55)
 blade=join(blade,x-end,1.38)
 blade=join(blade,u-27,2.4)+12*(1-ease((x-23)/29))
 blade=join(blade,19-z,4)
 shape=union(d,blade,9.5)
 # Tuck a rolling fillet into the existing deck below the visible surface.
 base=np.interp(y,Y[:h.shape[1]],h[i])
 cap=join(z-base+.40,base-6-z,1.2)
 cap=join(cap,abs(y-20.6)-4.2,1.2)
 cap=join(cap,abs(x-74)-21,2.0)
 field[i]=union(shape,cap,6.3)
im=vtk.vtkImageData()
im.SetDimensions(*field.shape[::-1])
im.SetSpacing(step,step,step)
im.SetOrigin(Z[0],Y[0],X[0])
im.GetPointData().SetScalars(numpy_to_vtk(field.ravel()))
iso=vtk.vtkFlyingEdges3D()
iso.SetInputData(im)
iso.SetValue(0,0)
iso.Update()
m=iso.GetOutput()
v=vtk_to_numpy(m.GetPoints().GetData())[:,::-1]
f=vtk_to_numpy(m.GetPolys().GetConnectivityArray()).reshape(-1,3)
v[:,2]-=ease((v[:,0]-81)/30)*(.12*np.maximum(0,v[:,1]-39)**1.32)*ease((v[:,2]-24)/16)
v[:,1]+=4.1*ease((v[:,0]-95)/16)*ease((v[:,2]-22)/9)*(1-ease((v[:,2]-31)/23))
assert (np.cross(v[f[:,1]],v[f[:,2]])*v[f[:,0]]).sum()>0
np.savez(Path(sys.argv[1])/'wing.npz',v=v,f=f)
