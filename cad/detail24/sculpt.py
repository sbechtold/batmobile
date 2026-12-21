"""Apply local exterior relief after smoothing. Dimensions in assembly mm."""
from pathlib import Path
import vtk,sys,numpy as np
from vtk.util.numpy_support import vtk_to_numpy
from scipy.interpolate import PchipInterpolator
D=Path(sys.argv[1]);P=Path(__file__).resolve().parent
r=vtk.vtkSTLReader();r.SetFileName(str(D/'joined.stl'));r.Update();mesh=r.GetOutput()
pts=vtk_to_numpy(mesh.GetPoints().GetData())
def s(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
def gate(x,a,b,w):return s((x-a)/w)*s((b-x)/w)
def curve(x,k,v):return PchipInterpolator(k,v)(np.clip(x,min(k),max(k)))
def rect(x,y,w,h,r):
 a=abs(x)-w+r;b=abs(y)-h+r
 return np.hypot(np.maximum(a,0),np.maximum(b,0))+np.minimum(np.maximum(a,b),0)-r
def band(t,r,edge=.38):return s((r+.5*edge-abs(t))/edge)
def roundbar(t,r):return np.sqrt(np.maximum(0,1-(t/r)**2))*band(t,r,.34)
# Parameterize upper faces of the joined webs and side panels separately.
# A uniform Laplacian distributes crowded samples around former recessed details.
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import spsolve
faces=vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape(-1,3)
def edges(mask):
 f=faces[mask[faces].any(1)]
 a,b=f.ravel(),np.roll(f,1,1).ravel()
 A=coo_matrix((np.ones(len(a)),(a,b)),shape=(len(pts),)*2).tocsr()
 return A
x,y,z=pts.T
side=(x>-42.8)&(x<27.5)&(abs(y)>28)&(z>8.1)&(z<30.1)
A=edges(side)
sel=np.flatnonzero(side)
L=diags(np.asarray(A.sum(1)).ravel())-A
for axis in (0,2):
 f=pts[:,axis].copy();f[sel]=0
 pts[sel,axis]=spsolve(L[sel][:,sel],-(L[sel]@f))
# Fair the junction only on the upper shell, leaving the wing tips untouched.
x,y,z=pts.T
line=curve(x,[43,46,55,65,75,80,85,89.5],[35.35,35.7,35.24,34.38,33.05,32.15,31.14,29.25])
web=gate(x,41,92,3)*gate(abs(y),19,26.2,1.8)*gate(z-line,-1.45,3.2,1.15)
j=np.flatnonzero(web>0)
A=edges(web>0)[j];A=diags(1/np.asarray(A.sum(1)).ravel())@A
for _ in range(44):
 pts[j]+=.46*web[j,None]*(A@pts-pts[j])
x,y,z=pts.T
blend=gate(x,42,92,5)*gate(abs(y),19.5,26.4,1.9)*gate(z-line,-1.5,2.55,1.3)
pts[:,2]+=blend*(line+.105*(abs(y)-23.65)**2-.04*(abs(y)-23.65)-z)
# Relax the lower junction, where a nearly tangent boolean cut creates slivers.
local=gate(x,73.5,77,1.1)*gate(abs(y),20,23,.9)*gate(z,22.6,25.7,1.05)
k=np.flatnonzero(local>0)
A=edges(local>0)[k];A=diags(1/np.asarray(A.sum(1)).ravel())@A
for _ in range(6):pts[k]+=.55*local[k,None]*(A@pts-pts[k])

# Design the two sides in a common coordinate frame. Reuse only exterior vertices.
x,y,z=pts.T
i=np.where((x>-42)&(x<27)&(abs(y)>28)&(z>8)&(z<30))[0]
x,y,z=pts[i].astype(float).T
b=curve(x,[-42,-38,-30,-20,-10,0,10,15,20,25,28],[35.9,34.9,33.8,32.6,31.3,31,32.2,33.6,35.3,37.7,39.7])+.22*np.exp(-((z-16)/9)**2)
q=np.clip((x+38)/45,0,1)
rel=np.zeros_like(x)
# Three swept headers and rolled couplings with continuous backing.
for j in range(3):
 center=10.65+3.36*j+(1.8+.94*j)*q+1.4*s((q-.82)/.15)+.58*s((.13-q)/.13)
 rad=1.13+.13*q
 coupling=sum(band(x-u,.78,.52) for u in [-34,-20,-8,4.8])
 pipe=(.45+1.55*roundbar(z-center,rad)+.57*coupling)*band(z-center,rad+.22*coupling,.5)
 rel=np.maximum(rel,pipe*gate(x,-39.6,8.6,1.5))
# Service panel with inset slats and fasteners.
d=rect(x+23.5,z-25,8.2,2.92,1.0)
panel=.35*s(-d/.38)+1.12*band(d,.48,.44)
for k in range(6):panel+=.69*band(x+28.45-k*1.98-.26*(z-25),.48,.42)*band(z-25,1.46)
for u in [-30,-17]:panel+=.78*band(np.hypot(x-u,z-25),.64)
rel=np.maximum(rel,panel)
# Ribbed collector between the pipes and intake.
d=rect(x+1.6,z-16.75,4.1,5.65,1.4)
collector=(2.48+.66*band(d+.64,.45)+.55*sum(band(x-u,.42) for u in [-3.25,-1.6,.05])*band(z-16.75,3.85))*s((.36-d)/.7)
rel=np.maximum(rel,collector)
# Two concentric rims with solid recessed throat and radial vanes.
dx=(x-16.35)/1.07;dz=z-18.5;rad=np.hypot(dx,dz)
ring=.66*band(rad,8.88,.68)+2.75*band(rad-7.32,.87,.62)+.72*band(rad-8.62,.32,.42)
ring+=.98*band(rad-5.77,.34,.43)+1.05*band(rad,1.72,.5)+.61*band(rad,1.0,.45)
ring+=.78*band(np.sin(6*np.arctan2(dz,dx)+.19*rad)*rad/6,.36,.37)*gate(rad,1.52,5.76,.4)
rel=np.maximum(rel,ring)
w=gate(x,-42,27,2.35)*gate(z,8.1,29.95,1.55)*s((abs(y)-28)/1.6)
pts[i,1]=np.sign(y)*(abs(y)+w*(b+rel-abs(y)))
# V21 deck profile plus six lips per bank. Each slopes up toward the rear edge.
x,y,z=pts.T
i=np.where((x>68)&(x<98)&(abs(y)<18)&(z>26))[0]
x,y,z=pts[i].astype(float).T;y=abs(y)
c=curve(x,[30,35,45,57,70,83,96,104],[53,51.9,48.1,43.5,39,35,30.5,29.1])
base=curve(x,[30,45,60,75,90,100,104],[36.3,35.4,34.4,32.9,30,25.8,23])
width=curve(x,[30,40,55,72,90,104],[21.5,23.4,24,24,23,20])
top=base+(c-base)*(1-(y/width)**2)**1.28
t=np.clip((y-4.2)/11,0,1)
deck=np.zeros(len(pts),bool)
deck[i]=(z>top-1.09)&(x>69)&(x<97)&(y<17.7)&(y>1.2)
A=edges(deck)
sel=np.flatnonzero(deck)
L=diags(np.asarray(A.sum(1)).ravel())-A
for axis in (0,1):
 f=pts[:,axis].copy();f[sel]=0
 pts[sel,axis]=spsolve(L[sel][:,sel],-(L[sel]@f))
x,y,z=pts[i].astype(float).T;y=abs(y)
c=curve(x,[30,35,45,57,70,83,96,104],[53,51.9,48.1,43.5,39,35,30.5,29.1])
base=curve(x,[30,45,60,75,90,100,104],[36.3,35.4,34.4,32.9,30,25.8,23])
width=curve(x,[30,40,55,72,90,104],[21.5,23.4,24,24,23,20])
top=base+(c-base)*(1-(y/width)**2)**1.28
t=np.clip((y-4.2)/11,0,1)
lips=np.zeros_like(x)
for k in range(6):
 u=x-(73+3.0*k+4*t*t)
 lips+=1.68*s((u+1.22)/1.6)*s((1.09-u)/.49)*gate(y,3.15,16.05,1.05)
w=gate(x,69,97,3.2)*gate(y,1.45,17.7,1.65)*deck[i]
pts[i,2]=z+w*(top+.04+lips-z)
# Feather the ends of the fillet into the haunch without softening the louvers.
x,y,z=pts.T
region=gate(x,42,94,4)*gate(abs(y),19,27.25,2.35)*gate(z-line,-1.15,2.5,1.0)
j=np.flatnonzero(region>0)
A=edges(region>0)[j];A=diags(1/np.asarray(A.sum(1)).ravel())@A
for _ in range(30):
 pts[j]+=.48*region[j,None]*(A@pts-pts[j])
mesh.GetPoints().Modified();mesh.Modified()
def write(m,path):
 wr=vtk.vtkSTLWriter();wr.SetFileTypeToBinary();wr.SetInputData(m);wr.SetFileName(str(path));assert wr.Write()
write(mesh,D/'v24-assembly.stl')
t=vtk.vtkTransform();t.Translate(0,0,-mesh.GetBounds()[4]);f=vtk.vtkTransformPolyDataFilter();f.SetInputData(mesh);f.SetTransform(t);f.Update()
write(f.GetOutput(),D/'Batmobile-V24-shell.stl')
