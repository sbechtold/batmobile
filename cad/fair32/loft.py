"""Continuous analytic bonnet and canopy profiles. Keep the inner skin independent."""
from pathlib import Path
import vtk,numpy as np
from scipy.sparse import csr_matrix,csgraph
from scipy.interpolate import CubicSpline
from vtk.util.numpy_support import vtk_to_numpy
D=Path('build/m32')
r=vtk.vtkSTLReader();r.SetFileName('build/m31/shell.stl');r.Update()
mesh=r.GetOutput();p=vtk_to_numpy(mesh.GetPoints().GetData());f=vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape(-1,3)
def ramp(t,a,b):
 u=np.clip((t-a)/(b-a),0,1);return u**3*(10-15*u+6*u*u)
def band(t,a,b,w):return ramp(t,a,a+w)*ramp(t,b,b-w)
def bell(t,w):return np.exp(-(t/w)**2)
def spline(t,xs,ys):return CubicSpline(xs,ys,bc_type='natural')(np.clip(t,xs[0],xs[-1]))
x,y,z=p.T
m=(x>-90)&(x<24)&(abs(y)<23)&(z>28)
h=f[m[f].all(1)]
i=h.ravel();j=np.roll(h,1,1).ravel()
A=csr_matrix((np.ones(len(i)),(i,j)),shape=(len(p),len(p)))
k,l=csgraph.connected_components(A,directed=False)
top=l==l[np.argmax(z*m)]
assert top.sum()>95000
# Leave mechanical surfaces, fine machinery and lower seams at their source positions.
x0,y0,z0=p.astype(float).T.copy();y0=abs(y0)
fair=np.load(D/'fair.npy')
use=np.maximum(ramp(z0,29,36),ramp(y0,30,36))*ramp(z0,5,10)
use*=1-band(x0,-49,41,4)*ramp(z0,34,27)
for ax,zc,rad in [(-72.12,13,14.25),(66.88,15.125,16.35)]:
 d=np.hypot(x0-ax,np.maximum(z0-zc,0))-rad
 use*=ramp(d,.25,3.1)
p[:]+=use[:,None]*(fair-p)

ids=np.flatnonzero(top)
x,y,z=p[ids].astype(float).T;y=abs(y)
# Fair the main turbine cover into the cowl with no intermediate crest.
c=spline(x,[-92,-81,-66,-50,-33,-20,0,24],[36.25,36.75,38.15,39.85,40.55,40.85,41.0,41.5])
cross=spline(y,[0,5,10,13,15,16.5,18,19.8,22,23],[0,.21,.85,1.48,2.12,3.02,4.95,6.55,6.94,7])
cross+=ramp(x,-32,-76)*(.010*y*y)*ramp(y,21,14)
hood=c-cross
# Cowl and two curved glass surfaces meet a swept, raised roof.
bow=x+21.5-.021*y*y
crown=45.95+.128*x-.003*y*y-.000017*y**4
end=np.hypot(np.minimum(x-4,0),y*(.97-.005*x))-15.6
taper=ramp(y,23,16)
canopy=ramp(bow,-2,16)
surface=hood+(crown-hood)*canopy
surface-=.54*bell(bow,.77)
surface+=.24*bell(y,1.75)*ramp(bow,1,-3)-.45*bell(y,.62)*ramp(bow,1,-3)
glass=band(x,-22,23,6)*ramp(bow,0,4)
surface+=glass*(.48*ramp(end,1.1,-.6)-.40*bell(end,.68)-.28*ramp(y,.5,1.4)*ramp(end,-1,1))
surface+=.33*bell(y,.85)*band(bow,.4,12,2.4)
weight=band(x,-89,23.8,12)*ramp(y,22.7,18.9)*ramp(z,27.8,29.1)
p[ids,2]=z+(surface-z)*weight
# Fair lower outer fender breaks without moving the inside wheel faces.
x,y,z=p.astype(float).T;side=np.sign(y);y=abs(y)
delta=spline(x,[-116,-111,-107,-104,-100,-95,-91,-86,-80,-70,-62,-57,-54,-51,-48,-43,-38], [0,-.25,-1.1,-.8,.45,.62,.45,0,0,0,0,-.2,-.38,.6,1.0,.32,0])
y+=delta*ramp(y,27,35)*ramp(z,3,8)
# Front and rear side skins. The cutting radii and the inner walls are retained.
for xx,yy,right,left,ax,cz,rad,roof in [
 ([-109,-100,-92,-82,-70,-62,-55,-51,-46,-42],[33.6,38.8,41.3,42.5,42.65,42.2,41.2,39.75,37.05,35.3],-44,-106,-72.12,13,14.25,34.5),
 ([36,42,50,60,70,80,86,93,99,104],[44.5,46.6,47.55,47.95,47.95,47.25,46,43.7,40.85,38.8],101,38,66.88,15.125,16.35,46.8)]:
 width=spline(x,xx,yy)
 h=roof-(.014*np.maximum(0,ax-x)**2 if ax<0 else .017*np.maximum(0,x-ax)**2)
 target=width-.0023*(z-.54*h)**2-.055*np.maximum(z-h+5,0)**2
 lip=np.hypot(x-ax,np.maximum(z-cz,0))-rad
 W=band(x,left,right,7)*band(z,4,roof,6)*ramp(z,h-.5,h-5)
 W*=ramp(y,width-3.6,width-.55)*ramp(lip,-.08,1.9)
 if ax<0: W*=1-ramp(x,-89,-98)*ramp(z,22,14)
 y+=W*(target-y)
# Smooth continuous transition at the scoop lip and rear crown.
x+=1.75*ramp(z,48.5,54)*band(x,18,40,10)*ramp(y,22,11)
z-=1.15*band(x,18,53,13)*ramp(z,43,53)*ramp(y,25,14)
p[:]=np.column_stack([x,side*y,z])
exec(Path(__file__).with_name('save.py').read_text())
