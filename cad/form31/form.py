"""Photo-guided body redesign in assembly coordinates. X from nose to tail."""
import vtk,numpy as np
from vtk.util.numpy_support import vtk_to_numpy
from scipy.interpolate import PchipInterpolator
from pathlib import Path
D=Path("build/m31")
r=vtk.vtkSTLReader();r.SetFileName('build/m31/sub.stl');r.Update()
mesh=r.GetOutput();p=vtk_to_numpy(mesh.GetPoints().GetData());f=vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape(-1,3)
base=p.copy()
def ramp(x,a,b):
 q=np.clip((x-a)/(b-a),0,1);return q*q*(3-2*q)
def band(x,a,b,w):return ramp(x,a,a+w)*ramp(x,b,b-w)
def bump(t,w):return np.exp(-(t/w)**2)
def line(x,knots,vals):return PchipInterpolator(knots,vals)(np.clip(x,knots[0],knots[-1]))
x,y,z=p.astype(float).T;s=np.sign(y);y=abs(y)
# Preserve wheel wells and screw pads. Flare the nose and sweep in behind the arch.
front=line(x,[-118,-111,-102,-89,-78,-68,-58,-48,-40,-31,-16,2],[.1,1.7,3,3.7,3.55,3.15,2.45,.3,-.9,-.6,.1,0])
y+=front*ramp(y,27.7,38)
# Move the fender trailing edge forward while leaving the wheel slot in place.
x-=5.4*band(x,-57,-12,15)*ramp(y,27,36)*ramp(z,3,10)
# Taper the tail and tuck the tips inward. Start the sweep at the rear haunch.
fin=ramp(z,34,48)*ramp(y,22,30)
hip=line(x,[0,14,26,37,52,69,83,94,101,108],[0,1,2.6,1.45,1.45,1.45,1.4,.15,-1.65,-3.2])
y+=hip*ramp(y,31,43)*(1-fin)
y+=fin*line(x,[22,40,59,74,88,103,117],[0,1,1.9,1,-.5,-2.3,-5.9])
# Bring the central barrel forward, taper the prow. Preserve mount positions.
x-=6.3*ramp(x,-74,-104)*ramp(y,21,13)*ramp(x,-116,-104)*ramp(z,4,14)
x+=03.1*ramp(x,-100,-118)*ramp(y,16,33)*ramp(y,13,20)
# Rounded cockpit footprint seen from overhead, stronger windscreen rake.
x+=band(x,-50,26,29)*(-3.7+7.5*ramp(y,4,24))*ramp(z,30,39)
y+=1.95*band(x,-24,39,17)*ramp(z,33,43)*band(y,6,29,10)
# Side silhouette. Lower the nose shoulder, emphasize the rising belt and fins.
z+=line(x,[-118,-108,-95,-84,-73,-48,-30,-9,11,30,58,72,99,116],[-2,-2.4,-1,-.55,-.6,-1,-1.1,-1.2,-.55,.5,1.7,1.1,0,0])*ramp(y,18,27)*ramp(z,11+16*band(x,-104,-42,17),34)*ramp(z,50,43)
z+=fin*(.85*bump(x-97,16)-1.2*ramp(x,105,117))
z-=1.22*band(x,-99,-42,18)*ramp(y,16,9)*ramp(z,29,37)
# New paired long service doors with semicircular forward ends.
u=y-(27.7-.060*(x+49))
v=np.maximum(-58-x,0)
d=np.maximum(np.hypot(u,v)-6.2,x+23)
hood=band(x,-78,-17,9)*band(y,18,39,4)*ramp(z,29,33)
# Flatten earlier short louvers into a continuous fender crown before making recesses.
target=34.0-.012*(y-29)**2-.017*(x+54)
z+=.978*band(x,-87,-21,10)*band(y,18,38,4)*ramp(z,28,32)*(target-z)
detail=-.62*bump(d,.62)+.23*ramp(d,.45,-.6)
for xx in [-45,-43,-41,-39,-37,-35]:
 detail-=.64*bump(x-xx,.51)*ramp(abs(u),3.6,2.8)
detail-=.52*bump(np.maximum(abs(x+58)-1.25,abs(u)-2.25),.53)
z+=detail*hood
# Blend the two old rectangular hood tabs into the barrel.
z+=band(x,-54,-26,8)*band(y,8,20,4)*ramp(z,30,34)*.98*(38.15-.015*y*y-z)
# Fine longitudinal spine, cowl and tapered glazing reveal.
z+=band(x,-97,-17,8)*ramp(z,30,36)*(.39*bump(y,2.1)-.76*bump(y,.68))
cowl=x+24-10*(y/24)**2
z-=.52*bump(cowl,.74)*ramp(y,26,22)*ramp(z,30,35)
q=np.maximum(np.hypot(y*.87,np.minimum(0,x-1))-19.8,x-26)
z-=.66*bump(q,.72)*ramp(z,33,39)
z-=.7*band(x,-20,-5,3)*bump(y-1.15,.5)*ramp(z,36,40)
# Wraparound glazing and tapered roof. Rounded forward glass corners.
roof=np.hypot(np.minimum(0,x-3),y*(1.14-.008*x))-16.0
glass=band(x,-20,26,6)*ramp(z,36,41)
z+=glass*(.64*ramp(roof,1,-1)-.54*bump(roof,.72))
# Intake lip is swept back outboard.
x+=2.6*band(x,18,43,9)*ramp(y,6,18)*ramp(z,43,50)
# A recessed semicircular cowl follows the divided glass.
z-=.39*bump(cowl+1.65,.57)*ramp(y,26,22)*ramp(z,30,35)
# Draw the two engine bay seams and keep the aft louvers distinct.
q=np.maximum(53-x,abs(y)-18-.035*(90-x))
z-=.59*bump(q,.68)*band(x,49,100,5)*ramp(z,23,32)
# Side intake and pipe assembly projects from the pinched waist.
y+=3.5*band(x,-6,26,11)*ramp(y,26,33)*band(z,3,31,8)
p[:]=np.column_stack([x,s*y,z])
np.save(D/'original.npy',base)
exec(Path(__file__).with_name('save.py').read_text())
