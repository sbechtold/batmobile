"""Apply local exterior relief after smoothing. Dimensions in assembly mm."""
from pathlib import Path
import vtk,sys,numpy as np
from vtk.util.numpy_support import vtk_to_numpy
from scipy.interpolate import PchipInterpolator
D=Path(sys.argv[1]);P=Path(__file__).resolve().parent
r=vtk.vtkSTLReader();r.SetFileName(str(D/'rotor25.stl'));r.Update();mesh=r.GetOutput()
pts=vtk_to_numpy(mesh.GetPoints().GetData())
def s(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
def gate(x,a,b,w):return s((x-a)/w)*s((b-x)/w)
def curve(x,k,v):return PchipInterpolator(k,v)(np.clip(x,min(k),max(k)))
def rect(x,y,w,h,r):
 a=abs(x)-w+r;b=abs(y)-h+r
 return np.hypot(np.maximum(a,0),np.maximum(b,0))+np.minimum(np.maximum(a,b),0)-r
def band(t,r,edge=.38):return s((r+.5*edge-abs(t))/edge)
# Replace the entire circular relief, including the V24 hub and spokes.
x,y,z=pts.T
i=np.where((x>5)&(x<27)&(abs(y)>28)&(z>8)&(z<29))[0]
x,y,z=pts[i].astype(float).T
r=np.hypot((x-16.35)/1.07,z-18.5)
b=curve(x,[0,10,15,20,25,28],[31,32.2,33.6,35.3,37.7,39.7])+.22*np.exp(-((z-16)/9)**2)
lip=2.45*s((9.14-r)/1.17)-5.15*s((7.89-r)/1.22)+.42*band(r-7.96,.34,.54)
w=s((9.45-r)/.56)
pts[i,1]=np.sign(y)*(abs(y)+w*(b+lip-abs(y)))
# Flare the lower corners and bow the roof. Apply axis by axis.
x,y,z=pts.T
i=np.where((x>9)&(x<52)&(abs(y)<24)&(z>40))[0]
x,y,z=pts[i].astype(float).T
w=gate(x,10,51,15)*s((z-40)/7)
y+=np.sign(y)*w*np.minimum(abs(y),9.8)*(.45-.20*s((z-47)/6))*s((24-abs(y))/13)
z+=gate(x,10,50,15)*s((z-42)/10)*(.8-2.45*(y/14)**2)*s((21-abs(y))/6)
x+=gate(x,12,49,13)*s((z-43)/4)*s((21-abs(y))/5)*(-1.58+2.65*(y/14)**2+1.05*s((x-28)/3))
pts[i]=np.column_stack((x,y,z))
# Surface-following hood tooling. Isolate the outside by column.
x,y,z=pts.T
i=np.where((x>-96)&(x<-19)&(abs(y)<36)&(z>30))[0]
x,y,z=pts[i].astype(float).T;y=abs(y)
grid=np.zeros((400,200))
ij=(np.rint((x+96)*5).astype(int),np.rint(y*5).astype(int))
np.maximum.at(grid,ij,z)
from scipy.ndimage import maximum_filter
outer=s((z-maximum_filter(grid,5)[ij]+1.34)/.83)
# Center spine, small forward-facing scoop, and swept shoulders.
p=s((x+85)/61)
h=(.53*band(y,1.42-.69*p,.92)+.65*np.exp(-(y/2.4)**2))*gate(x,-94,-21,7)
h+=gate(x,-77,-39,1.05)*s((-39-x)/31)*(1.66*band(y,2.28,.95)+.39*band(y-2.17,.36,.51))
u=y-2.35-10*s((x+73)/44)
h+=(.85*np.exp(-((u-2)/2.4)**2)-.25*band(u,.56,.84))*gate(x,-75,-26,10)
h+=.67*band(y-2.14,.45,.52)*gate(x,-82,-63,5)
h+=.45*band(x+76,.69,.59)*band(y,2.2)
h+=.48*band(x+91.2-.033*y*y,.43,.61)*gate(y,1.35,13,1.45)
if "--bare-hood" in sys.argv: h.fill(0)
# Paired access panels on the fenders, five backed louvers each.
d=rect(x+64,y-27,10.6,5.45,1.7)
h+=.49*band(d,.39,.59)+.19*s(-d/.7)
for k in range(5):
 u=x+64.5-1.84*k-.026*(y-27)**2
 h+=1.27*s((u+1.25)/1.45)*s((.57-u)/.5)*band(y-27,4.35,.79)
h+=.58*band(rect(x+70,y-27,1.21,3.18,.84),.4,.55)
pts[i,2]=z+h*outer
# Fair the lip and the outer corners only, away from mechanical relief.
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import spsolve
faces=vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape(-1,3)
def edges(mask):
 f=faces[mask[faces].any(1)]
 a,b=f.ravel(),np.roll(f,1,1).ravel()
 A=coo_matrix((np.ones(len(a)),(a,b)),shape=(len(pts),)*2).tocsr()
 return A
x,y,z=pts.T
w=gate(x,-100,-93.7,1.48)*gate(z,31.6,38.1,1.65)*s((12-abs(y))/4)
w+=gate(x,19,35,6)*gate(abs(y),9,20,4)*gate(z,44,51.2,2.6)
j=np.flatnonzero(w>0)
A=edges(w>0)[j];A=diags(1/np.asarray(A.sum(1)).ravel())@A
for _ in range(44):
 pts[j]+=.46*w[j,None]*(A@pts-pts[j])
mesh.GetPoints().Modified();mesh.Modified()
def write(m,path):
 wr=vtk.vtkSTLWriter();wr.SetFileTypeToBinary();wr.SetInputData(m);wr.SetFileName(str(path));assert wr.Write()
if '--bare-hood' in sys.argv:
 write(mesh,D/'bare26.stl')
 sys.exit(0)
write(mesh,D/'v25-assembly.stl')
t=vtk.vtkTransform();t.Translate(0,0,-mesh.GetBounds()[4]);f=vtk.vtkTransformPolyDataFilter();f.SetInputData(mesh);f.SetTransform(t);f.Update()
write(f.GetOutput(),D/'Batmobile-V25-shell.stl')
