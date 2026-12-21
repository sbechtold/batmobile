from pathlib import Path
import sys,json
import numpy as np
from scipy import ndimage as ndi
import vtk
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent))
from check import raster,v,meshcheck
X,Y,Z=v.X,v.Y,v.Z;H=v.H
x=X[None,None,:]; y=Y[None,:,None]; z=Z[:,None,None]
old=np.load(P.parent/'simplified-shell-v15/simplified.npz')['shell']
a=old.copy()
records=json.loads((v.W/'components.json').read_text())
# Re-form the existing fin silhouette into rounded, flared rear fenders.
# Only the fin portion above the original rear haunch is removed.
for r in records[8:10]:
 s,m=v.materialize(r)
 fin=np.zeros_like(a);fin[s]=m
 side=1 if r['bounds'][0][1]>0 else -1
 # Existing fender/haunch core protects the blended fin roots.
 fs,fm=v.materialize(records[1 if side>0 else 0]);haunch=np.zeros_like(a);haunch[fs]=fm
 remove=fin&~ndi.binary_dilation(haunch,iterations=2)&(x>55)&(z>30)
 a[remove]=False
 # projection of original scalloped fin: preserve overall side outline
 proj=fin.any(axis=1)
 distance=ndi.distance_transform_edt(proj)*H
 # rounded edge thickness fades at polygon perimeter
 edge=np.sqrt(np.clip(distance/1.8,0,1))
 u=np.clip((X-54)/36,0,1);u=u*u*(3-2*u)
 # swept rear wing leans outward as it rises; lobes accent the scallops
 taper=np.clip((Z-30)/22,0,1)
 rear_edge=np.max(np.where(proj,X[None,:],-200),axis=1)
 back=np.clip(1-(rear_edge[:,None]-X[None,:])/22,0,1)
 # spaced flowing lobes on the trailing surface, not detached sticks
 phase=(Z[:,None]-33.5)*2*np.pi/5.7
 rib=(.5+.5*np.cos(phase))**2*back
 center=35.7+u[None,:]*(4.3*taper[:,None]-2.5*(1-taper[:,None])+1.0*rib)
 width=(1.2+u[None,:]*(3.4+2.7*rib))*edge
 # retain thickness at fine side tips; gaussian smoothing rounds them.
 width=np.where(proj,np.maximum(width,.7),0)
 add=proj[:,None,:]&(np.abs(side*y-center[:,None,:])<=width[:,None,:])&(x>=54)
 a|=add
 del fin,haunch,remove,add
# Smoothly raised rear engine cover, sloping toward the nozzle. The original cockpit stays intact.
xx=(X[None,:]-78)/25; yy=Y[:,None]/19.5
hump=5.9*np.maximum(1-xx**2,0)**1.5*np.maximum(1-yy**2,0)**1.6
hump*=np.clip((X[None,:]-59)/11,0,1)
surface=np.max(np.where(a,z,-20),axis=0)
# Smooth height for roof ridge normals and raised vent placement.
surface=ndi.gaussian_filter(surface,1.5)
add=(z>=surface[None,:,:]-1.15)&(z<=surface[None,:,:]+hump[None,:,:])&(hump[None,:,:]>.25)
a|=add
del add
# Sculpted curved vent banks, ribs anchored into the deck. Replace tiny previous bars via blended cover.
surface=np.max(np.where(a,z,-20),axis=0);surface=ndi.gaussian_filter(surface,1.1)
def ellipsoid(cx,cy,cz,rx,ry,rz,value=True):
 xi=np.flatnonzero(abs(X-cx)<=rx);yi=np.flatnonzero(abs(Y-cy)<=ry);zi=np.flatnonzero(abs(Z-cz)<=rz)
 if not len(xi)*len(yi)*len(zi):return
 sl=np.ix_(zi,yi,xi)
 mask=((X[xi][None,None,:]-cx)/rx)**2+((Y[yi][None,:,None]-cy)/ry)**2+((Z[zi][:,None,None]-cz)/rz)**2<=1
 local=a[sl];local[mask]=value;a[sl]=local
for sign in [-1,1]:
 for k in range(6):
  for t in np.linspace(0,1,48):
   cy=sign*(4.1+10.8*t);cx=76.0+3.0*k+3.5*t*t
   iz=np.argmin(abs(Y-cy));ix=np.argmin(abs(X-cx));cz=surface[iz,ix]+.37
   r=.94*(.75+.25*np.sin(np.pi*t))
   ellipsoid(cx,cy,cz,r,r,.87)
# Rear jet: solid rounded shroud and stepped annular exit, retaining clearance below.
rho=np.sqrt(y*y+(z-17.0)**2)
# body-integrated rear bell, slightly raised collar
a|=(x>=101)&(x<=108.5)&(rho<=np.interp(X,[101,103,105.5,107.2,108.5],[11.7,12.3,12.0,11.5,10.8])[None,None,:])&(z>=6.5)
# continuous round recessed nozzle opening (blind recess, not through body)
a&=~((x>=103.2)&(rho<=np.interp(X,[103.2,105.5,108.5,110],[7.8,8.7,9.2,9.2])[None,None,:])&(z>=6.7))
# raised inner concentric lip, visible round center and four blind round ports
a|=(x>=103.0)&(x<=104.7)&(rho<=7.15)&(z>=6.7)
for yy in [-3.1,3.1]:
 for zz in [13.9,20.1]:
  a&=~((x>=103.7)&((y-yy)**2+(z-zz)**2<=1.45**2))
# Tapered exhaust pipes, two per side. Large round taillights, smaller lower lamps.
for sign in [-1,1]:
 for yy in [14.0,20.1]:
  # short socket bonded into previous rear panel
  r=np.sqrt((y-sign*yy)**2+(z-9.3)**2)
  a|=(x>=102.5)&(x<=108.2)&(r<=np.interp(X,[102.5,104.5,106.8,108.2],[2.8,2.75,2.5,2.35])[None,None,:])&(z>=6.5)
  a&=~((x>=105.5)&(r<=1.25))
 for zz,rr in [(17.8,3.3),(10.9,2.45)]:
  ellipsoid(104.5,sign*36.3,zz,3.35,rr,rr)
  ellipsoid(106.5,sign*36.3,zz,1.6,rr*.82,rr*.82)
# No new geometry within the mounting seam or original axle/tire empty envelope.
a[Z<6.5]=old[Z<6.5]
v.wheel_cut(a,1.25)
a,_,cc=v.largest(a);print('largest component',cc.max(),flush=True)
np.savez_compressed(P/'v16-mask.npz',shell=a)
# Reconstruct continuous surface using smoothed signed distance. This removes the repeated
# voxel ledges while retaining thin ribs, unlike repeated binary voxelization.
# Use narrow smoothing around mating seam and front detail, stronger on broad top surfaces.
print('distance field',flush=True)
d=ndi.distance_transform_edt(a).astype(np.float32)-ndi.distance_transform_edt(~a).astype(np.float32)
d=np.clip(d,-7,7)
fine=ndi.gaussian_filter(d,.75)
coarse=ndi.gaussian_filter(d,2.25)
# preserve fine turbine, lower headlight, wheel arches and screw holes; rear details moderate.
wz=np.clip((Z-12)/10,0,1)
wx=1-.72*np.exp(-((X+106)/12)**2)
w=wz[:,None,None]*wx[None,None,:]
# reduce broad smoothing locally on thin rear vent ribs, fin edge and tail features
detail=(x>72)&(x<98)&(abs(y)<17)&(z>29)&(z<42)
w=np.where(detail,w*.48,w)
w=np.where((x>65)&(abs(y)>27)&(z>36),w*.72,w)
field=(fine+(coarse-fine)*w).astype(np.float32)
del d,fine,coarse,w
print('meshing',flush=True)
im=vtk.vtkImageData();im.SetDimensions(*map(int,v.N));im.SetSpacing(H,H,H);im.SetOrigin(*v.ORIGIN);im.GetPointData().SetScalars(numpy_to_vtk(field.ravel(),deep=True))
mc=vtk.vtkFlyingEdges3D();mc.SetInputData(im);mc.SetValue(0,0);mc.ComputeNormalsOff();mc.Update()
co=vtk.vtkPolyDataConnectivityFilter();co.SetInputConnection(mc.GetOutputPort());co.SetExtractionModeToLargestRegion();co.Update()
clean=vtk.vtkCleanPolyData();clean.SetInputConnection(co.GetOutputPort());clean.Update()
smooth=vtk.vtkWindowedSincPolyDataFilter();smooth.SetInputConnection(clean.GetOutputPort());smooth.SetNumberOfIterations(36);smooth.SetPassBand(.06);smooth.BoundarySmoothingOff();smooth.FeatureEdgeSmoothingOff();smooth.NonManifoldSmoothingOff();smooth.NormalizeCoordinatesOn();smooth.Update()
poly=smooth.GetOutput()
# Preserve un-decimated mesh to prevent long irregular triangles on curved panels.
normal=vtk.vtkPolyDataNormals();normal.SetInputData(poly);normal.ConsistencyOn();normal.AutoOrientNormalsOn();normal.SplittingOff();normal.Update();poly=normal.GetOutput()
edges=vtk.vtkFeatureEdges();edges.SetInputData(poly);edges.BoundaryEdgesOn();edges.NonManifoldEdgesOn();edges.FeatureEdgesOff();edges.ManifoldEdgesOff();edges.Update()
print('triangles',poly.GetNumberOfCells(),'bad edges',edges.GetOutput().GetNumberOfCells(),'bounds',poly.GetBounds(),flush=True)
assert edges.GetOutput().GetNumberOfCells()==0
def write(poly,path):
 wr=vtk.vtkSTLWriter();wr.SetFileName(str(path));wr.SetInputData(poly);wr.SetFileTypeToBinary();wr.Write()
name='batmobile-body-v16-smooth-rear'
write(poly,P/(name+'-assembly.stl'))
t=vtk.vtkTransform();t.Translate(0,0,-poly.GetBounds()[4]);tf=vtk.vtkTransformPolyDataFilter();tf.SetTransform(t);tf.SetInputData(poly);tf.Update();write(tf.GetOutput(),P/(name+'.stl'))
print('complete',flush=True)
