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
a=np.load(P.parent/'continuous-rear-v17/v17-mask.npz')['shell']
old=np.load(P.parent/'simplified-shell-v15/simplified.npz')['shell']
records=json.loads((v.W/'components.json').read_text())
def s01(t):
 t=np.clip(t,0,1);return t*t*(3-2*t)
def topof(a):return np.max(np.where(a,z,-20),axis=0)
def ell(cx,cy,cz,rx,ry,rz,value=True):
 xi=np.flatnonzero(abs(X-cx)<=rx);yi=np.flatnonzero(abs(Y-cy)<=ry);zi=np.flatnonzero(abs(Z-cz)<=rz)
 if not len(xi)*len(yi)*len(zi):return
 sl=np.ix_(zi,yi,xi);m=((X[xi][None,None,:]-cx)/rx)**2+((Y[yi][None,:,None]-cy)/ry)**2+((Z[zi][:,None,None]-cz)/rz)**2<=1
 local=a[sl];local[m]=value;a[sl]=local
# A broad sculpted wing, built as a loft in rear-facing YZ sections.
# Smooth main web, with four curved reinforcing ridges and scalloped outer edge.
# Keep the original fender support, not the earlier corrugated thin fin.
zz=np.clip(Z,26,53.5)
def curve(vals): return PchipInterpolator(*vals)(zz)
# Inboard edge dips toward the rear deck; outer edge climbs outwards.
yin=curve(([26,30,34,38,42,46,49,51.5,53.5],[35,34,31.0,27.4,25.4,28.1,32.5,35.5,39.3]))
yout=curve(([26,30,34,38,42,46,49,51.5,53.5],[36,38,40.3,42.0,43.7,45.2,46.0,46.2,44.8]))
# Small rounded scallops near the edge only. Main web does not oscillate.
peaks=[33.9,39.6,45.0,50.6]
edgewave=sum(np.exp(-((zz-p)/.98)**2) for p in peaks[:3])
yout+=1.0*edgewave
u=(abs(Y)[None,:]-yin[:,None])/np.maximum(yout-yin,.2)[:,None]
t=np.clip(u,0,1)
# Long leading sweep rising from the rear haunch into the high tip.
xf=curve(([26,30,34,38,42,46,49,51.5,53.5],[90,76,59,49,52,63,76,88,103]))
xb=curve(([26,30,34,38,42,46,49,51.5,53.5],[96,101,103,106,109,112,114,115,114]))
# Rounded swept fan; each ridge arcs forward as it approaches its inboard root.
xmid=xf[:,None]+(xb-xf)[:,None]*(t**.83)
fanphase=Z[:,None]-3.0*np.sin(np.pi*t)*(.6+.4*t)
ridge=sum(np.exp(-((fanphase-p)/.96)**2) for p in peaks)
ridge*=s01((t-.13)/.48)* (1-.40*s01((Z[:,None]-50.3)/2.6))
# A solid sculptural web, thicker at the root with a rounded edge.
# X thickness accounts for the oblique normal; avoid fragile fins.
half=3.8+3.0*np.sin(np.pi*t)
half*=np.sqrt(np.clip(np.minimum(t,1-t)/.075,0,1))
half=np.maximum(half,.65)
# Add relief to the rear face, with a slight corresponding front-face curvature.
back=xmid+half+4.4*ridge
front=xmid-half+.7*ridge
# Compress the rim geometry to keep total shell length at the old envelope.
back=np.minimum(back,117.)
for side,haidx in [(-1,0),(1,1)]:
 fs,fm=v.materialize(records[haidx]);ha=np.zeros_like(a);ha[fs]=fm
 reg=(side*y>23)&(x>47)&(z>27)&~ndi.binary_dilation(ha,iterations=2)
 a[reg]=False
 add=(side*y>=0)&(u[:,:,None]>=0)&(u[:,:,None]<=1)&(z>=26)&(z<=(53.5-.95*((abs(y)-42.4)/4.7)**2))&(x>=front[:,:,None])&(x<=back[:,:,None])
 a|=add
 del ha,reg,add
# Directly sculpt a continuous rear crown; replace the old scoop-to-deck junction
# rather than deforming the old lump. Smoothly descending crown and widening shoulder.
top=topof(a);xs=np.clip(X,30,104)
c=PchipInterpolator([30,35,45,57,70,83,96,104],[53.0,51.9,48.1,43.5,39.0,35.0,30.5,29.1])(xs)
base=PchipInterpolator([30,45,60,75,90,100,104],[36.3,35.4,34.4,32.9,30.0,25.8,23.0])(xs)
wd=PchipInterpolator([30,40,55,72,90,104],[21.5,23.4,24.0,24.0,23.0,20.0])(xs)
f=np.maximum(1-(abs(Y[:,None])/wd[None,:])**2,0)**1.28
target=base[None,:]+(c-base)[None,:]*f
mix=s01((X-30)/10)[None,:]*s01((104.5-X)/5)[None,:]*s01((26-abs(Y))/5)[:,None]
dest=top+(target-top)*mix
# Take out previous rib shapes inside new vent bank region, before adding clean ribs.
local=(X[None,:]>72)&(X[None,:]<99)&(abs(Y[:,None])<17)
dest=np.where(local,target,dest)
# Directly replace the upper roof. Filled volume later receives a clean barrel cavity.
region=(mix>.005)&(top>25)
for j,i in zip(*np.where(region)):
 lo=max(24., min(top[j,i],dest[j,i])-6.0)
 if X[i]>98:lo=max(lo,26.0)
 a[:,j,i]=np.where(Z>=lo,Z<=dest[j,i],a[:,j,i])
# Fresh six curved vent ribs, each distinct and smoothly anchored.
surf=ndi.gaussian_filter(topof(a),1.1)
for sign in [-1,1]:
 for k in range(6):
  for t in np.linspace(0,1,54):
   cy=sign*(4.2+11*t);cx=73.0+3.0*k+4.0*t*t
   j=np.argmin(abs(Y-cy));i=np.argmin(abs(X-cx));cz=surf[j,i]+.45
   r=.86*(.75+.25*np.sin(np.pi*t))
   ell(cx,cy,cz,r,r,.95)
# Rebuild side mechanical features: three pipe runs are separately legible,
# supported continuously along the body. Pipe center follows local side contour.
# Use underlying side surface from V15 without heavy global smoothing.
for sign in [-1,1]:
 # x,z side silhouette from current body before adding pipes
 side_top=np.max(np.where(a,sign*y,-60),axis=1)
 side_top=ndi.gaussian_filter(side_top,1.0)
 for k in range(3):
  for t in np.linspace(0,1,160):
   cx=-38+44*t
   cz=10.3+3.25*k+2.7*s01((t-.84)/.16)+.7*s01((.13-t)/.13)
   i=np.argmin(abs(X-cx));l=np.argmin(abs(Z-cz))
   cy=sign*(side_top[l,i]+.45)
   ell(cx,cy,cz,1.24,1.45,1.22)
  # Couplings integrated into pipe near the endpoints and one mid-body location.
  for cx in [-35,-14,2]:
   t=(cx+38)/44;cz=10.3+3.25*k+2.7*s01((t-.84)/.16)+.7*s01((.13-t)/.13)
   i=np.argmin(abs(X-cx));l=np.argmin(abs(Z-cz));cy=sign*(side_top[l,i]+.48)
   ell(cx,cy,cz,1.3,1.8,1.53)
 # Side inlet bellmouth restored with its native attachment geometry.
 for r in records[38:40] if sign<0 else records[49:51]:
  sl,m=v.materialize(r);a[sl]|=m
 # Six crisp mechanical louvres embedded in curved haunch, taper at both ends.
 for k in range(6):
  for t in np.linspace(0,1,55):
   cx=26.7+.44*k+10.2*t;cz=8.9+3.12*k+.32*t
   i=np.argmin(abs(X-cx));l=np.argmin(abs(Z-cz))
   cy=sign*(side_top[l,i]+.45)
   r=.83*(.65+.35*np.sin(np.pi*t))
   ell(cx,cy,cz,.88,r+0.52,r)
# One clean open-bottom cavity: rectangular side walls, smoothly crowned barrel ceiling.
# Fill old under-cockpit pocket/rib volume inside the external envelope only.
top=topof(a)
cavw=PchipInterpolator([-89,-78,-55,-32,-15,18,42,65,86],[18.3,22.,25.,24.4,25.0,25.2,26.0,24.6,18.5])(np.clip(X,-89,86))
cavz=PchipInterpolator([-89,-60,-43,-25,-15,0,35,58,75,86],[28,31.6,32.2,32.8,36.1,39.0,41.8,37.2,32.0,28.5])(np.clip(X,-89,86))
# Cylindrical / elliptical roof cap, vertical side walls up to the spring line.
spring=21.0
cap=spring+(cavz[None,:]-spring)*np.sqrt(np.maximum(1-(abs(Y[:,None])/cavw[None,:])**2,0))
# Keep nominal skin at least 2 mm at roof; smooth limiter avoids local jagged transitions.
roof_limit=ndi.gaussian_filter(top,2.0)-2.1
cap=np.minimum(cap,roof_limit)
region=(x>=-89)&(x<=86)&(abs(y)<=27.7)&(z>=6.5)&(z<=top[None,:,:])
# Fill the central underbody volume, then remove a single regular tooling cavity.
a|=region
cut=(x>=-89)&(x<=86)&(abs(y)<cavw[None,None,:])&(z<=cap[None,:,:])
a&=~cut
# Preserve exact downward envelopes of real hardware plus 0.6mm local clearance.
paths=[P.parent/'front-bore-v14/batmobile-front-drive-chassis-v14-front-bore-5p5-assembly.stl',P.parent/'cleanup-v10/front-drive-one-piece-cover-v8-flange-relief-assembly.stl',P.parent.parent/'rev5/out/front-drive-compound-gear-test-assembly.stl',P.parent/'bicone-v8/front-axle-bicone-gear-v8-tight-assembly.stl']
paths+=list((P.parent/'cleanup-v10').glob('motor-*-visual.stl'))
paths+=list((P.parent.parent/'rev6/out').glob('*strap-[01]-assembly.stl'))
raw=np.zeros_like(a)
# Chassis plate not included in 0.6 mm expansion, to preserve mating feet.
for path in paths[1:]:raw|=raster(path)
raw|=(x>=-5)&(x<=49)&(abs(y)<=13.5)&(z>=6.5)&(z<=24.5)
margin=ndi.binary_dilation(raw,structure=v.ball(2))
sweep=np.maximum.accumulate(margin[::-1],axis=0)[::-1]
a&=~sweep
# Reconstruct the visible inner front wheel well wall as a symmetric arch panel.
# The previous cavity opened one side into the drivetrain relief; this panel
# sits just inboard of the tire and outside the compound gear hardware.
frontwall=((x-v.XF)**2+np.maximum(z-v.ZF,0)**2<=12.2**2)&(abs(y)>=23.05)&(abs(y)<=25.0)&(z>=6.5)
print('front wall vs hardware margin voxels',int((frontwall&sweep).sum()),flush=True)
a|=frontwall&~sweep
# Vertical assembly: retain both U-slots and both swept tire clearances.
for xc,zc,od,track,ww in [(v.XF,v.ZF,20,64,12),(v.XR,v.ZR,30.25,78,16)]:
 slot=((x-xc)**2+np.maximum(z-zc,0)**2<=3.6**2)
 env=((x-xc)**2+np.maximum(z-zc,0)**2<=(od/2+.85)**2)&(abs(y)>=track/2-ww/2-.9)&(abs(y)<=track/2+ww/2+.9)
 a&=~slot;a&=~env
# Restore the four insert bores at exactly their prior voxel locations.
prior=np.load(P.parent/'continuous-rear-v17/v17-mask.npz')['shell']
for xx,yy in v.MOUNTS:
 guard=((x-xx)**2+(y-yy)**2<=4.0**2)&(z<=12.25)
 a[guard]=prior[guard]
# Preserve the complete approved nose and rotor backing, avoiding cavity breakthrough.
a[:,:,X<-84.0]=prior[:,:,X<-84.0]
prior19=np.load(P.parent/'fin-rebuild-v20/v20-mask.npz')['shell']
finzone=(x>46)&(abs(y)>23)&(z>25)
a=np.where(finzone,a,prior19)
del prior19
# Aesthetic-only upper shell edits. The source mechanical mask remains immutable.
old21=np.load(P.parent/'fin-rebuild-v20/v20-mask.npz')['shell']
# Smooth hood and front fender crowns, preserving the recessed front intake and wheel contours.
orig_top=topof(a); valid=orig_top>10
sm=ndi.gaussian_filter(np.where(valid,orig_top,0.),(5.8,7.5))/np.maximum(ndi.gaussian_filter(valid.astype(float),(5.8,7.5)),1e-8)
hweight=s01((X+96)/11)[None,:]*s01((-25-X)/12)[None,:]*s01((37-abs(Y))/4)[:,None]
# Keep the twin fender/center hood valleys crisply separated.
hweight*=s01((15-abs(Y[:,None]))/3)
tgt=orig_top+np.clip(sm-orig_top,-.55,1.15)*hweight
for j,i in zip(*np.where(hweight>.001)):
 lo=max(23.,min(orig_top[j,i],tgt[j,i])-1.6)
 a[:,j,i]=np.where(Z>=lo,Z<=tgt[j,i],a[:,j,i])
# Side intake and exposed pipes: sculpt relief into the outer side only.
# Ring is a blind cosmetic bellmouth, not a through-hole.
base=PchipInterpolator([-44,-38,-30,-20,-10,0,10,15,20,25,30],[36.8,34.9,33.8,32.6,31.3,31.0,32.2,33.6,35.3,37.7,40.8])(np.clip(X,-44,30))
base=base[None,:]+.24*np.exp(-((Z[:,None]-16)/9)**2)
xx=X[None,:];zz2=Z[:,None]
rr=np.sqrt(((xx-16.2)/1.08)**2+(zz2-18.3)**2)
ring=3.1*np.exp(-((rr-7.3)/1.05)**2)+.65*np.exp(-((rr-8.2)/2.1)**2)
ring-=.55*np.exp(-(rr/5.6)**4)
# Powered-looking pipework with two runs and distinct coupling housings.
q=np.clip((xx+38)/44,0,1);active=s01((xx+40)/4)*s01((9-xx)/4)
low=10.0+3.3*q+1.15*np.sin(np.pi*q)
up=13.0+6.4*q
pipe1=(1.10+1.15*q)*np.exp(-((zz2-low)/(1.05+.25*q))**2)*active
pipe2=(.82+1.05*q)*np.exp(-((zz2-up)/(1.02+.28*q))**2)*active
housing=3.45*np.exp(-((xx+1.5)/4.6)**4-((zz2-15.5)/3.3)**4)
collars=np.maximum.reduce([2.3*np.exp(-((xx-xc)/.75)**2-((zz2-(13+6.4*np.clip((xc+38)/44,0,1)))/2.1)**2) for xc in [-27,-13,-7,4]])
elbow=2.25*np.exp(-((xx-6)/2.5)**2-((zz2-19.5)/2.6)**2)
# Low-profile rectangular service panel above the mechanical pipes.
dl=np.sqrt(np.maximum(abs(xx+23)-7.0,0)**2+np.maximum(abs(zz2-25)-1.7,0)**2)+np.minimum(np.maximum(abs(xx+23)-7,abs(zz2-25)-1.7),0)-.6
panel=.68*np.exp(-(dl/.55)**2)
target=base+np.maximum.reduce([ring,pipe1,pipe2,housing,collars,elbow,panel])
weight=s01((xx+42)/4)*s01((28-xx)/4)*s01((zz2-8.9)/2.1)*s01((29-zz2)/2.5)
for sign in [-1,1]:
 sid=sign*Y
 out=np.max(np.where(a,sid[None,:,None],-99),axis=1)
 dest=out+(target-out)*weight
 for k,i in zip(*np.where(weight>.001)):
  # only edit outside surface; preserve the existing cavity + at least 2.4mm shell.
  idx=np.flatnonzero(a[k,:,i]&(sid>0))
  if not len(idx):continue
  inner=np.min(sid[idx]);safe=max(inner+2.4,28.8)
  new=max(safe,dest[k,i])
  if out[k,i]<safe:continue
  a[k,:,i]=np.where(sid>=safe,sid<=new,a[k,:,i])
# Forward-facing roof scoop: rounded shallow pocket, retaining solid roof behind it.
drect=(np.maximum(abs(y)-7.5,0)/2.5)**2+((z-50.0)/2.0)**2
rim=(np.maximum(abs(y)-8.7,0)/2.8)**2+((z-50.0)/2.65)**2
lip=(x>=26.2)&(x<=29.7)&(rim<=1)&(z>47.3)
a|=lip
a&=~((x>=25.8)&(x<=31.0)&(drect<=1)&(z>47.3))
# Strengthen the center divider of the existing two-piece windshield.
surf=topof(a)
for cx in np.linspace(-27,-13,55):
 i=np.argmin(abs(X-cx));j=np.argmin(abs(Y));cz=surf[j,i]
 ell(cx,0,cz+.10,.70,.65,.50)
# Mechanical geometry invariant at the voxel datum. Limit changes to external skin.
fin=(x>46)&(abs(y)>23)&(z>25)
hood=(x>-96)&(x<-25)&(z>23)&(abs(y)<15)
sidezone=(x>-42)&(x<28)&(abs(y)>28.7)&(z>8.9)&(z<29)
scoop=(x>25.5)&(x<31.5)&(abs(y)<12)&(z>47.3)
divider=(x>-28)&(x<-12)&(abs(y)<1.1)&(z>34)
a=np.where(fin|hood|sidezone|scoop|divider,a,old21)
print('protected cells changed',int(((a!=old21)&~(fin|hood|sidezone|scoop|divider)).sum()),flush=True)
del old21
a,_,cc=v.largest(a);print('largest',cc.max(),'discarded',cc.sum()-cc.max(),flush=True)
np.savez_compressed(P/'v21-mask.npz',shell=a)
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
# Keep deliberate sharp mechanical side details, the thin fin edges and vent ridges.
w=np.where((x>-41)&(x<40)&(abs(y)>29)&(z>7)&(z<27),0.20,w)
w=np.where((x>52)&(abs(y)>29)&(z>29),.30,w)
w=np.where((x>71)&(x<99)&(abs(y)<17)&(z>26)&(z<43),.12,w)
# Make the cavity's long straight walls and barrel ceiling gently smooth.
w=np.where((x>-83)&(x<87)&(abs(y)<26)&(z<35),.65,w)
w=np.where((x>25)&(x<32)&(abs(y)<13)&(z>47),.08,w)
w=np.where((x>-42)&(x<28)&(abs(y)>28.7)&(z>9)&(z<29),.12,w)
w=np.where((x>65)&(abs(y)>30)&(z>48),.42,w)
field=(fine+(coarse-fine)*w).astype(np.float32)
# Analytic cavity surface (sub-voxel) removes staircase contours on the barrel.
# Only adjust near the cavity surfaces, without touching the outer skin,
# insert feet, wheel openings or the swept hardware envelopes.
cf=np.minimum(np.minimum(cavw[None,None,:]-abs(y),cap[None,:,:]-z),np.minimum(x+89,86-x))
weight=np.clip((1.25-abs(cf))/.45,0,1)
weight*=((z>7)&(z<top[None,:,:]-1.0)&~sweep)
# Leave the end transitions and both wheel arches exactly as cut.
weight*=s01((x+83)/3)*s01((83-x)/3)
weight*=s01((abs(x-v.XF)-12)/5)*s01((abs(x-v.XR)-17)/5)
field=(field*(1-weight)+np.clip(-cf/H,-5,5)*weight).astype(np.float32)
del cf,weight
del d,fine,coarse,w
print('meshing',flush=True)
im=vtk.vtkImageData();im.SetDimensions(*map(int,v.N));im.SetSpacing(H,H,H);im.SetOrigin(*v.ORIGIN);im.GetPointData().SetScalars(numpy_to_vtk(field.ravel(),deep=True))
mc=vtk.vtkFlyingEdges3D();mc.SetInputData(im);mc.SetValue(0,0);mc.ComputeNormalsOff();mc.Update()
co=vtk.vtkPolyDataConnectivityFilter();co.SetInputConnection(mc.GetOutputPort());co.SetExtractionModeToLargestRegion();co.Update()
clean=vtk.vtkCleanPolyData();clean.SetInputConnection(co.GetOutputPort());clean.Update()
smooth=vtk.vtkWindowedSincPolyDataFilter();smooth.SetInputConnection(clean.GetOutputPort());smooth.SetNumberOfIterations(65);smooth.SetPassBand(.035);smooth.BoundarySmoothingOff();smooth.FeatureEdgeSmoothingOff();smooth.NonManifoldSmoothingOff();smooth.NormalizeCoordinatesOn();smooth.Update()
poly=smooth.GetOutput()
# Local windowed-sinc relaxation on broad upper hood only. Blend to exactly
# zero near protected wheels, mating faces, nose and interior barrel.
relax=vtk.vtkWindowedSincPolyDataFilter();relax.SetInputData(poly);relax.SetNumberOfIterations(150);relax.SetPassBand(.005);relax.NormalizeCoordinatesOn();relax.Update()
pp=vtk_to_numpy(poly.GetPoints().GetData());qq=vtk_to_numpy(relax.GetOutput().GetPoints().GetData())
ix=np.clip(np.rint((pp[:,0]-X[0])/H).astype(int),0,len(X)-1);iy=np.clip(np.rint((pp[:,1]-Y[0])/H).astype(int),0,len(Y)-1)
tt=topof(a)[iy,ix]
ww=s01((pp[:,0]+94)/12)*s01((-30-pp[:,0])/12)*s01((pp[:,2]-24)/5)*s01((pp[:,2]-tt+1.7)/1.3)
ww*=s01((15-abs(pp[:,1]))/3)

pp[:]+=np.clip(qq-pp,-.7,.7)*ww[:,None]
poly.GetPoints().Modified();poly.Modified()
# Preserve un-decimated mesh to prevent long irregular triangles on curved panels.
normal=vtk.vtkPolyDataNormals();normal.SetInputData(poly);normal.ConsistencyOn();normal.AutoOrientNormalsOn();normal.SplittingOff();normal.Update();poly=normal.GetOutput()
edges=vtk.vtkFeatureEdges();edges.SetInputData(poly);edges.BoundaryEdgesOn();edges.NonManifoldEdgesOn();edges.FeatureEdgesOff();edges.ManifoldEdgesOff();edges.Update()
print('triangles',poly.GetNumberOfCells(),'bad edges',edges.GetOutput().GetNumberOfCells(),'bounds',poly.GetBounds(),flush=True)
assert edges.GetOutput().GetNumberOfCells()==0
def write(poly,path):
 wr=vtk.vtkSTLWriter();wr.SetFileName(str(path));wr.SetInputData(poly);wr.SetFileTypeToBinary();wr.Write()
name='batmobile-body-v21-cosmetic-refinement'
write(poly,P/(name+'-assembly.stl'))
t=vtk.vtkTransform();t.Translate(0,0,-poly.GetBounds()[4]);tf=vtk.vtkTransformPolyDataFilter();tf.SetTransform(t);tf.SetInputData(poly);tf.Update();write(tf.GetOutput(),P/(name+'.stl'))
print('complete',flush=True)
