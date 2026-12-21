"""V30. Coordinates in mm. Retain the V29 mechanical datum mesh."""
from pathlib import Path
import numpy as np,vtk
from vtk.util.numpy_support import vtk_to_numpy
from scipy.interpolate import PchipInterpolator
D=Path('build/m30')
r=vtk.vtkSTLReader();r.SetFileName('build/m30/sub.stl');r.Update()
mesh=r.GetOutput();pts=vtk_to_numpy(mesh.GetPoints().GetData())
x,y,z=pts.astype(float).T;side=np.sign(y);y=abs(y)
def s(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
def ramp(t,a,b):return s((t-a)/(b-a))
def gate(t,a,b,e):return ramp(t,a,a+e)*ramp(t,b,b-e)
def curve(t,a,b):return PchipInterpolator(a,b)(np.clip(t,a[0],a[-1]))
def bell(t):return np.exp(-t*t)
# Fair the outer side of the lower frame into the body, retaining the plate seat.
edge=curve(x,[-117,-114,-111,-107,-101,-95,-89,-55,-49,-46,-43,-40,-36,-29,-20,-9,0,8,16,22,26,30,34,39,45,50,83,92,98,102,105],
 [24,29,32.5,35.6,37.5,38.4,39,39.1,39.2,38.3,36.6,35.1,34.5,33.75,32.8,31.5,31,31.9,34,36.7,39.1,42.2,43.6,44.9,45.8,46.1,46,45.3,44.6,43.1,39])
w=(gate(x,-115,-86.37,4)+gate(x,-57.87,50.73,2.4)+gate(x,83.07,105,3.3))*ramp(z,11,8.6)
skin=edge-2.35*((np.maximum(0,11-z))/8)**2
u=y-skin
# Spread vertices on horizontal ledges; keep the lower edge on the bed.
z+=w*np.clip(u,-2,2)*.36*ramp(z,3.05,5)*ramp(u,-3.9,-1.85)
y+=w*ramp(u,-4.1,-1.85)*.87*(-u)
# Sweep side plumbing down toward the front. The pressure duct follows it.
mid=gate(x,-55,46,14)*ramp(y,26,30)*ramp(z,33,22)
z-=mid*(z-3)*(.06+.39*ramp(x,0,-39))
x-=gate(x,-47,47,29)*3*ramp(y,26.3,30)*gate(z,3,39,6)
# Lower shoulders and retain round tire clearance up to the springline.
out=ramp(y,15,25)
front=curve(x,[-118,-112,-104,-97,-90,-83,-74,-62,-50,-41,-28,-15,-5,6,20,38,55,70,85,99],
 [0,-2,-3.2,-2.7,-2.4,-4.2,-5.85,-5.7,-5.3,-4.9,-4.7,-4.6,-4.2,-3.5,-1.65,1.5,2.45,2.55,1.05,0])
start=13+14.32*gate(x,-105,-39,17)+18.53*gate(x,36,97,14)
u=np.maximum(0,z-start)
outer=front*np.minimum(1,u/np.maximum(8.9,40.75-start))
outer*=ramp(x,99,87)*ramp(z,49,41)
# Inner hood over drive envelope. Keep room over the motor and forward clips.
drop=curve(x,[-100,-95,-91,-83,-72,-63,-56,-50,-45,-41,-33,-25,-20,-16,-10,-4,7,21,30,42,60,78,101],
 [0,.35,2.4,6.9,8,7.6,6.9,5.7,4.75,4.15,3.2,2.6,2.5,3.2,4.6,5.35,4.25,2.5,2.1,1.95,1.65,.7,0])
motor=gate(x,-51,-7,5)*ramp(y,21,12)
floor=16+motor*(20.35-0.032*(y-2)**2)
floor=np.maximum(floor,16+18*gate(x,-49,-30,5)*ramp(y,21,16))
floor=np.maximum(floor,16+15*gate(x,-67,-48,6)*ramp(y,17,10))
scale=np.minimum(1,np.maximum(0,z-floor)/np.maximum(6.7,36.7-floor))
z+=out*outer-(1-out)*drop*scale
# Windshield rake and canopy rising toward the scoop.
x+=gate(x,-31,16,15)*4.5*ramp(z,35,42)*ramp(y,27,17)
# Recess the tapered side glass between the A pillar and roof duct.
lo=36.1+.083*(x+13);hi=41.4+.145*x
q=np.minimum.reduce([z-lo,hi-z,x+13-.91*(z-36),23-x-.22*(z-40)**2])
y-=.68*ramp(q,-.55,.68)*ramp(y,13,18)
# Round under the nose lip and ease the rocker ends into each wheel opening.
x+=2.4*ramp(x,-104,-117)*ramp(z,10,3)
z-=.9*gate(x,-89,-23,17)*ramp(z,29,38)*ramp(y,18,26)
# Crown of the fins blends into the rising hip; trailing edge turns down.
tip=gate(x,63,141,30)*ramp(y,24,32)*ramp(z,34,47)
z+=tip*(.6*bell((x-92)/18)-.75*ramp(x,106,117))
pts[:]=np.column_stack((x,side*y,z))
def save(name):
 mesh.GetPoints().Modified();mesh.Modified()
 wr=vtk.vtkSTLWriter();wr.SetFileTypeToBinary();wr.SetInputData(mesh);wr.SetFileName(str(D/name));assert wr.Write()
save('styled.stl');pts[:,2]-=3;save('Batmobile-V30-shell.stl')

np.save(D/'vertices.npy',pts);np.save(D/'index.npy',vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape(-1,3))
