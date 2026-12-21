"""Replace only the upper bonnet and front fender surfaces with smooth loft sections.
No remesh, scaling, or changes to mounting or interior geometry."""
from pathlib import Path
import sys,numpy as np,vtk
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import map_coordinates
from vtk.util.numpy_support import vtk_to_numpy
P=Path(__file__).resolve().parent;prev=P.parent/'cosmetic-v21';sys.path.insert(0,str(P.parent));from check import v
r=vtk.vtkSTLReader();r.SetFileName(str(prev/'batmobile-body-v21-cosmetic-refinement-assembly.stl'));r.Update();poly=r.GetOutput()
pp=vtk_to_numpy(poly.GetPoints().GetData());old=pp.copy()
X,Y,Z=v.X,v.Y,v.Z
mask=np.load(prev/'export-mask.npz')['shell']
top=np.max(np.where(mask,Z[:,None,None],-99.),axis=0)
# Signed distance below the highest occupied layer, used only to protect inner skin.
x,y,z=old.T;ay=abs(y)
zz=map_coordinates(top,[(y-Y[0])/v.H,(x-X[0])/v.H],order=1,mode='nearest')
def s(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
# Curved bonnet sections from turbine shroud to the canopy. The centerline is
# gently raised and the shoulders fan out into the original side valleys.
xs=np.array([-98,-95,-90,-85,-75,-65,-55,-45,-35,-28,-23,-20])
ys=np.array([0,4,8,12,16,20])
hs=np.array([
[35.9,35.5,34.2,30.1,25.7,29.0],
[37.2,36.9,35.7,33.3,27.6,30.7],
[38.2,37.9,36.9,34.7,30.0,32.8],
[38.0,37.7,36.9,35.2,31.6,34.0],
[37.4,37.1,36.5,35.3,32.7,34.5],
[36.9,36.7,36.1,35.0,32.9,34.3],
[36.5,36.3,35.7,34.9,33.0,34.0],
[36.0,35.8,35.3,34.6,33.2,33.6],
[35.4,35.2,34.9,34.3,33.3,32.9],
[34.9,34.8,34.5,34.0,33.2,32.8],
[34.7,34.5,34.2,33.8,33.1,32.8],
[36.1,35.5,35.0,34.0,33.4,32.9]])
# Sample a continuous tensor PCHIP surface densely, then interpolate on it.
def surface(xs,ys,hs):
 xx=np.arange(xs[0],xs[-1]+.051,.1);yy=np.arange(ys[0],ys[-1]+.051,.1)
 a=PchipInterpolator(xs,hs,axis=0)(xx)
 b=PchipInterpolator(ys,a,axis=1)(yy)
 return map_coordinates(b,[(x-xs[0])/.1,(ay-ys[0])/.1],order=3,mode='nearest')
hc=surface(xs,ys,hs)
wc=s((x+98)/8)*s((-20-x)/4.5)*s((18-ay)/5)*s((z-29)/4)
# Front fenders: deliberately curved crowns rather than flat plates.
xf=np.array([-112,-110,-105,-100,-95,-90,-85,-75,-65,-55,-45,-35,-28,-23])
yf=np.array([17,20,24,28,32,36,39])
hf=np.array([
[16,18,19,19,17,13,8],
[19,20.4,20.9,20.8,19.4,15,8],
[22,25.0,25.6,25.7,24.7,20.0,10],
[24,28.0,28.8,28.9,28.4,26.5,20],
[27,30.9,31.5,31.8,31.4,29.8,23],
[29.7,32.8,34.0,34.2,33.8,32.2,25],
[31.5,34.0,35.2,35.6,35.0,33.8,26],
[32.4,34.7,36.1,36.4,36.0,34.6,26],
[32.4,34.4,35.8,36.0,35.7,34.5,26],
[32.6,34.1,35.5,35.6,35.3,33.9,25],
[33.0,33.5,35.0,35.1,34.6,32.9,24],
[33.2,33.0,34.6,34.5,33.2,31,23],
[33.2,32.8,34.3,34.2,32.3,29,22],
[33.1,33.0,33.9,33.8,31.3,28,21]])
hfend=surface(xf,yf,hf)
wf=s((x+112)/5)*s((-23-x)/10)*s((ay-17)/5)*s((38-ay)/4)*s((z-16)/5)
# The exposed upper skin is selected by distance from the original top.
# Weight is zero for all inner vertices more than 1.25 mm beneath that skin.
guard=s((z-zz+1.25)/.8)*(zz>14)
# Downward motion bounded to avoid materially thinning the nominal 2 mm wall.
dc=np.clip(hc-z,-.35,2.4);df=np.clip(hfend-z,-.35,1.8)
delta=guard*(wc*dc+wf*df)
pp[:,2]+=delta
# Local fairing at the crown of the turbine shroud and the adjacent
# hood shoulders. Rotor, headlights, and all inside geometry stay fixed.
poly.GetPoints().Modified();poly.Modified()
f=vtk.vtkWindowedSincPolyDataFilter();f.SetInputData(poly);f.SetNumberOfIterations(28);f.SetPassBand(.025);f.NormalizeCoordinatesOn();f.FeatureEdgeSmoothingOff();f.BoundarySmoothingOff();f.NonManifoldSmoothingOff();f.Update()
fair=vtk_to_numpy(f.GetOutput().GetPoints().GetData())-pp
lip=s((x+101)/4)*s((-85-x)/5)*s((15-ay)/4)*s((z-31)/3)
edge=s((x+100)/5)*s((-25-x)/6)*s((ay-10)/4)*s((21-ay)/4)*s((z-25)/5)*guard
w=np.maximum(lip,.7*edge)
# Restrict movement to less than a fraction of the existing nominal wall.
pp[:]+=np.clip(fair,-.35,.35)*w[:,None]
changed=np.any(pp!=old,axis=1)
assert not (changed&((x>=-20)|(z<=16)|(x<=-112))).any()
assert np.array_equal(pp[~changed],old[~changed])
print('vertices',len(pp),'moved',changed.sum(),'max up',float(delta.max()),'max down',float(delta.min()),'bounds of moved',old[changed].min(0),old[changed].max(0),flush=True)
poly.GetPoints().Modified();poly.Modified()
def write(p,path):
 w=vtk.vtkSTLWriter();w.SetFileName(str(path));w.SetInputData(p);w.SetFileTypeToBinary();assert w.Write()
name='batmobile-body-v22-refined-hood'
write(poly,P/(name+'-assembly.stl'))
t=vtk.vtkTransform();t.Translate(0,0,-poly.GetBounds()[4]);f=vtk.vtkTransformPolyDataFilter();f.SetTransform(t);f.SetInputData(poly);f.Update();write(f.GetOutput(),P/(name+'.stl'))
