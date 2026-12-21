"""Apply local exterior relief after smoothing. Dimensions in assembly mm."""
from pathlib import Path
import vtk,sys,numpy as np
from vtk.util.numpy_support import vtk_to_numpy
from scipy.interpolate import PchipInterpolator
D=Path(sys.argv[1]);P=Path(__file__).resolve().parent
r=vtk.vtkSTLReader();r.SetFileName(str(D/'bare26.stl'));r.Update();mesh=r.GetOutput()
pts=vtk_to_numpy(mesh.GetPoints().GetData())
def s(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
def gate(x,a,b,w):return s((x-a)/w)*s((b-x)/w)
def curve(x,k,v):return PchipInterpolator(k,v)(np.clip(x,min(k),max(k)))
# Continuous circular transverse sections, fading out at the windshield.
x,y,z=pts.T
i=np.where((x>-96)&(x<-19)&(abs(y)<18)&(z>29))[0]
x,y,z=pts[i].astype(float).T;y=abs(y)
t=s((x+84)/66)
crown=40.25-.00145*(x+77)**2
R=19.3+12*t
target=crown+np.sqrt(R*R-y*y)-R
# Select only the upper sheet, allowing for the low fender valleys.
ref=curve(x,[-96,-90,-75,-60,-45,-30,-19],[37,38.15,37.45,36.75,35.85,34.95,35.9])
ref-=(.018+.000056*y*y)*(1-.7*t)*y*y
w=gate(x,-95,-19,10)*s((17.1-y)/5.25)*s((z-ref+1.94)/1.16)
pts[i,2]=z+w*(target-z)
# Shared roof and deck arc. Shift the vent banks with their substrate.
x,y,z=pts.T
i=np.where((x>24)&(x<108.3)&(abs(y)<23)&(z>25))[0]
x,y,z=pts[i].astype(float).T;y=abs(y)
a=np.array([29.,54.46]);b=np.array([107.,28.32]);R=193.
v=b-a
cx,cz=(a+b)/2+np.array([v[1],-v[0]])*np.sqrt(R**2/(v@v)-.25)
arc=cz+np.sqrt(R*R-(x-cx)**2)
old=curve(x,[25,27,29,31,33,35,37,40,43,45,50,55,60,65,70,75,80,85,90,95,98,101,103,105,107,108],
 [53.23,54.04,54.46,54.37,54,53.17,52.09,50.43,49,48.12,46.14,44.14,42.4,40.61,38.97,37.44,35.9,34.24,32.36,30.71,30.05,29.47,29.16,28.89,28.32,27.43])
# Full displacement through the upper sheet only. Fade across shoulders.
span=22.5-7*s((x-88)/18)
weight=np.cos(np.pi*.5*np.minimum(y/span,1))**2
gap=old-z
w=gate(x,26.8,108,2.8)*weight*s((5.25-gap)/3.75)
pts[i,2]=z+w*(arc-old)
print('Circle center and radius',cx,cz,R)
# Tuck the projecting upper lip back, blending the scoop jambs into the canopy.
x,y,z=pts.T
pts[:,0]+=1.65*gate(x,16,29,4)*s((z-48)/5)*s((17-abs(y))/7)
from scipy.sparse import coo_matrix,diags
x,y,z=pts.T
w=gate(x,17,48,10)*gate(abs(y),8,21,5)*gate(z,42,52,4)
j=np.flatnonzero(w>0)
f=vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape(-1,3)
f=f[(w[f]>0).any(1)]
A=coo_matrix((np.ones(f.size),(f.ravel(),np.roll(f,1,1).ravel())),shape=(len(pts),)*2).tocsr()[j]
A=diags(1/np.asarray(A.sum(1)).ravel())@A
for _ in range(120):
 pts[j]+=.45*w[j,None]*(A@pts-pts[j])
mesh.GetPoints().Modified();mesh.Modified()
def write(m,path):
 wr=vtk.vtkSTLWriter();wr.SetFileTypeToBinary();wr.SetInputData(m);wr.SetFileName(str(path));assert wr.Write()
write(mesh,D/'v26-assembly.stl')
t=vtk.vtkTransform();t.Translate(0,0,-mesh.GetBounds()[4]);f=vtk.vtkTransformPolyDataFilter();f.SetInputData(mesh);f.SetTransform(t);f.Update()
write(f.GetOutput(),D/'Batmobile-V26-shell.stl')
