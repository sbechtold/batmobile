from pathlib import Path
import sys,json
import numpy as np
from scipy import ndimage as ndi
from scipy.interpolate import PchipInterpolator
import vtk
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent))
from check import raster,v,meshcheck
X,Y,Z=v.X,v.Y,v.Z;H=v.H
x=X[None,None,:];y=Y[None,:,None];z=Z[:,None,None]
a=np.load(P.parent/'smooth-rear-v16/v16-mask.npz')['shell']
# A single longitudinal crown: continuously descending from the existing scoop
# to the top of the jet shroud, rather than two independently raised lobes.
top=np.max(np.where(a,z,-20),axis=0)
center=PchipInterpolator([38,44,53,62,71,80,89,98,104],[52.6,50.2,46.65,43.35,40.1,36.9,33.8,30.6,29.1],extrapolate=False)
xs=np.clip(X,38,104)
c=center(xs)
# Use a broad, smooth rounded cross-section transitioning into the existing
# main deck at the body shoulders; the scoop's front lip and fins stay unchanged.
b=PchipInterpolator([38,50,62,72,82,92,100,104],[35.4,35.25,34.65,33.2,31.8,29.15,25.7,23.0])(xs)
w=PchipInterpolator([38,50,62,76,90,104],[21.,22.5,23.5,24.,23.5,20.0])(xs)
f=np.maximum(1-(abs(Y[:,None])/w[None,:])**2,0)**1.42
target=b[None,:]+(c-b)[None,:]*f
def smooth01(t):t=np.clip(t,0,1);return t*t*(3-2*t)
long=smooth01((X-37)/17)*smooth01((104.5-X)/4.5)
side=smooth01((25-abs(Y))/5)
mix=side[:,None]*long[None,:]
# Height warping the existing roof, not adding a solid block: retains the cavity.
# Quantized prior vent bars are flattened and replaced on the continuous deck.
delta=np.clip((target-top)*mix,-7.0,9.0)
delta=ndi.gaussian_filter(delta,.9)
# Inverse height transform: move the upper wall together, fade to zero well above
# all screw feet, axle supports and drivetrain, retaining the shell wall section.
for j in np.where(abs(Y)<25.5)[0]:
 for i in np.where((X>37)&(X<104.6))[0]:
  dz=delta[j,i]
  if abs(dz)<.025:continue
  upper=top[j,i]
  # Solid areas in tail: taper below roof, preserve nozzle bore and lamps.
  lower=max(21.5,upper-15)
  if X[i]>98:lower=max(lower,25)
  moved=Z+dz*smooth01((Z-lower)/max(upper-2.4-lower,1.5))
  # Continuous monotonic map prevents folding of thin shells.
  if np.any(np.diff(moved)<=.001):
   moved=Z+dz*np.clip((Z-lower)/max(upper-lower,abs(dz)+1),0,1)
  inds=np.clip(np.rint(np.interp(Z,moved,np.arange(len(Z)))).astype(int),0,len(Z)-1)
  a[:,j,i]=a[inds,j,i]
# Replace vent ridges on the new continuous curved deck.
surf=np.max(np.where(a,z,-20),axis=0);surf=ndi.gaussian_filter(surf,1.25)
def ellipsoid(cx,cy,cz,rx,ry,rz):
 xi=np.flatnonzero(abs(X-cx)<=rx);yi=np.flatnonzero(abs(Y-cy)<=ry);zi=np.flatnonzero(abs(Z-cz)<=rz)
 if not len(xi)*len(yi)*len(zi):return
 sl=np.ix_(zi,yi,xi)
 m=((X[xi][None,None,:]-cx)/rx)**2+((Y[yi][None,:,None]-cy)/ry)**2+((Z[zi][:,None,None]-cz)/rz)**2<=1
 local=a[sl];local|=m;a[sl]=local
for sign in [-1,1]:
 for k in range(6):
  for t in np.linspace(0,1,48):
   cy=sign*(4.1+10.8*t);cx=74.5+3*k+3.5*t*t
   j=np.argmin(abs(Y-cy));i=np.argmin(abs(X-cx))
   cz=surf[j,i]+.27;r=.88*(.76+.24*np.sin(np.pi*t))
   ellipsoid(cx,cy,cz,r,r,.85)
# Open-bottom U-slots across both axles. Cut entire downward swept axle envelope
# (6.8 mm nominal slot), plus vertical swept tire envelope at measured diameters.
# This guarantees clearance throughout a straight shell-lowering motion, not just at final position.
for xc,zc,od,track,ww in [(v.XF,v.ZF,20,64,12),(v.XR,v.ZR,30.25,78,16)]:
 slot=((x-xc)**2+np.maximum(z-zc,0)**2<=3.6**2)
 env=((x-xc)**2+np.maximum(z-zc,0)**2<=(od/2+.85)**2)&(abs(y)>=track/2-ww/2-.9)&(abs(y)<=track/2+ww/2+.9)
 print('axle slot mm3 removed',xc,(a&slot).sum()*H**3,'wheel swept removed',(a&env).sum()*H**3,flush=True)
 a&=~slot;a&=~env
a,_,cc=v.largest(a);print('largest',cc.max(),flush=True)
np.savez_compressed(P/'v17-mask.npz',shell=a)
# Reconstruct continuous surface using smoothed signed distance. This removes the repeated
# voxel ledges while retaining thin ribs, unlike repeated binary voxelization.
# Use narrow smoothing around mating seam and front detail, stronger on broad top surfaces.
print('distance field',flush=True)
d=ndi.distance_transform_edt(a).astype(np.float32)-ndi.distance_transform_edt(~a).astype(np.float32)
d=np.clip(d,-7,7)
fine=ndi.gaussian_filter(d,.75)
coarse=ndi.gaussian_filter(d,3.7)
# preserve fine turbine, lower headlight, wheel arches and screw holes; rear details moderate.
wz=np.clip((Z-12)/10,0,1)
wx=1-.72*np.exp(-((X+106)/12)**2)
w=wz[:,None,None]*wx[None,None,:]
# Broad panels receive stronger smoothing; thin window borders and raised details retain the fine field.
w=w*.90
# Fade smoothing toward the thin side ribs and nose.
w=np.where((abs(y)>22)&(z<24),w*.50,w)
# Preserve cockpit glazing boundaries and roof scoop lip.
w=np.where((x>-25)&(x<62)&(abs(y)>14)&(z>32),w*.55,w)
# reduce broad smoothing locally on thin rear vent ribs, fin edge and tail features
detail=(x>72)&(x<98)&(abs(y)<17)&(z>29)&(z<42)
w=np.where(detail,w*.32,w)
w=np.where((x>65)&(abs(y)>27)&(z>36),w*.54,w)
w=np.where((abs(x-v.XR)<5)&(z<20),w*.20,w)
w=np.where((abs(x-v.XF)<5)&(z<15),w*.20,w)
field=(fine+(coarse-fine)*w).astype(np.float32)
del d,fine,coarse,w
print('meshing',flush=True)
im=vtk.vtkImageData();im.SetDimensions(*map(int,v.N));im.SetSpacing(H,H,H);im.SetOrigin(*v.ORIGIN);im.GetPointData().SetScalars(numpy_to_vtk(field.ravel(),deep=True))
mc=vtk.vtkFlyingEdges3D();mc.SetInputData(im);mc.SetValue(0,0);mc.ComputeNormalsOff();mc.Update()
co=vtk.vtkPolyDataConnectivityFilter();co.SetInputConnection(mc.GetOutputPort());co.SetExtractionModeToLargestRegion();co.Update()
clean=vtk.vtkCleanPolyData();clean.SetInputConnection(co.GetOutputPort());clean.Update()
smooth=vtk.vtkWindowedSincPolyDataFilter();smooth.SetInputConnection(clean.GetOutputPort());smooth.SetNumberOfIterations(58);smooth.SetPassBand(.035);smooth.BoundarySmoothingOff();smooth.FeatureEdgeSmoothingOff();smooth.NonManifoldSmoothingOff();smooth.NormalizeCoordinatesOn();smooth.Update()
poly=smooth.GetOutput()
# Preserve un-decimated mesh to prevent long irregular triangles on curved panels.
normal=vtk.vtkPolyDataNormals();normal.SetInputData(poly);normal.ConsistencyOn();normal.AutoOrientNormalsOn();normal.SplittingOff();normal.Update();poly=normal.GetOutput()
edges=vtk.vtkFeatureEdges();edges.SetInputData(poly);edges.BoundaryEdgesOn();edges.NonManifoldEdgesOn();edges.FeatureEdgesOff();edges.ManifoldEdgesOff();edges.Update()
print('triangles',poly.GetNumberOfCells(),'bad edges',edges.GetOutput().GetNumberOfCells(),'bounds',poly.GetBounds(),flush=True)
assert edges.GetOutput().GetNumberOfCells()==0
def write(poly,path):
 wr=vtk.vtkSTLWriter();wr.SetFileName(str(path));wr.SetInputData(poly);wr.SetFileTypeToBinary();wr.Write()
name='batmobile-body-v17-continuous-rear-drop-on'
write(poly,P/(name+'-assembly.stl'))
t=vtk.vtkTransform();t.Translate(0,0,-poly.GetBounds()[4]);tf=vtk.vtkTransformPolyDataFilter();tf.SetTransform(t);tf.SetInputData(poly);tf.Update();write(tf.GetOutput(),P/(name+'.stl'))
print('complete',flush=True)
