from pathlib import Path
import sys,numpy as np, vtk
from scipy import ndimage as ndi
from vtk.util.numpy_support import vtk_to_numpy,numpy_to_vtk
P=Path(__file__).resolve().parent
# Avoid naming collision with rev7/build.py.
sys.path.insert(0,str(P.parent))
from check import raster,v,meshcheck
X,Y,Z=v.X,v.Y,v.Z; x=X[None,None,:];y=Y[None,:,None];z=Z[:,None,None];H=v.H
old=np.load(P/'base.npz')['shell']
cav=np.load(v.W/'shell.npz')['cavity']
# Single open interior, with smooth tapered transitions from solid front/rear fenders.
# Inner fender wall stays inboard of unused side pockets but outboard of the drivetrain.
knots=[(-120,13.6),(-108,13.6),(-96,17.0),(-84,20.8),(-72,22.0),(-60,23.0),(-52,26.2),(-46,27.0),(-25,25.5),(0,25.0),(22,25.5),(38,27.0),(47,28.0),(55,27.0),(66,26.0),(80,24.5),(91,17.8),(102,16.8),(120,16.8)]
w=np.interp(X,*np.array(knots).T);w=ndi.gaussian_filter1d(w,2)
side=abs(y)>=w[None,None,:]
# Fill only pre-existing interior volume, not exterior wheel/lighting/turbine geometry.
# Widen original cavity mask slightly into the existing interior skin at the base,
# closing thin seams around former lower pockets. Constrain to original core.
expanded=ndi.binary_dilation(cav,structure=v.ball(2.0))
core=np.load(v.W/'outer.npz')['core']
fill=(cav | (expanded&core&(z<=13.0)))&side&(z>=6.5)&~old
del expanded,core
v.wheel_cut(fill,1.25)
# preserve both full transverse axle rotation envelopes.
for xx,zz in [(v.XF,v.ZF),(v.XR,v.ZR)]:
 fill&=~(((x-xx)**2+(z-zz)**2)<=3.2**2)
# Four existing insert holes and screw-tip clearances retain their exact old raster representation.
mountguard=np.zeros(v.SHAPE,bool)
for xx,yy in v.MOUNTS:
 mountguard|=((x-xx)**2+(y-yy)**2<=4.0**2)&(z<12.4)
# Keep old insert-bore volume, allowing boss reinforcement above it.
for xx,yy in v.MOUNTS:
 fill&=~(((x-xx)**2+(y-yy)**2<=1.9**2)&(z<12.25))
# Remove original low ribs only within the known hollow volume, not exterior skin.
# Keep a single generously open central chamber; protect the four fastener footprints.
# Cut low ribs directly across the central opening rather than relying on its old erosion mask.
# Transition back into the existing wall above z13.5mm; the outer side skin remains outboard.
# Extra .3mm opening at seam avoids a narrow slit at the new solid fender wall.
cut_width=w[None,None,:]+.3-np.maximum(z-11.5,0)*.55
remove=old&(abs(y)<cut_width)&(z>=6.45)&(z<=15.0)&~mountguard
# Nose and exhaust exterior geometry not touched; retain transition around bosses.
remove&=(x>-88)&(x<86)
# Known hardware envelope: exact chassis and cover + drive parts + axles/battery/motor and straps.
paths=[P.parent/'front-bore-v14/batmobile-front-drive-chassis-v14-front-bore-5p5-assembly.stl',P.parent/'cleanup-v10/front-drive-one-piece-cover-v8-flange-relief-assembly.stl',P.parent.parent/'rev5/out/front-drive-compound-gear-test-assembly.stl',P.parent/'bicone-v8/front-axle-bicone-gear-v8-tight-assembly.stl']
raw=np.zeros(v.SHAPE,bool)
for path in paths:raw|=raster(path)
for path in (P.parent/'cleanup-v10').glob('motor-*-visual.stl'):raw|=raster(path)
for path in (P.parent.parent/'rev6/out').glob('*strap-[01]-assembly.stl'):raw|=raster(path)
raw|=(x>=-5)&(x<=49)&(abs(y)<=13.5)&(z>=6.5)&(z<=24.5)
# Downward swept hardware clearance only for newly filled pockets; prior chassis fit unaffected.
margin=ndi.binary_dilation(raw,structure=v.ball(2.0))
sweep=np.maximum.accumulate(margin[::-1],axis=0)[::-1]
fill&=~sweep
new=(old|fill)&~remove
# Any newly enclosed pockets from side filling are filled only within known original cavity.
# This prevents captive support pockets.
labels,n=ndi.label(~new);out=labels[0,0,0]
closed=(labels!=out)&(labels!=0);del labels
extra=closed&cav&~sweep&~mountguard
new|=extra
new,_,counts=v.largest(new)
print('old solid volume',old.sum()*H**3,'new',new.sum()*H**3,flush=True)
print('added cavity material',(new&~old).sum()*H**3,'removed ribs',(old&~new).sum()*H**3,'new sealed fill',extra.sum()*H**3,flush=True)
print('pre/post hardware intersection',(old&raw).sum()*H**3,(new&raw).sum()*H**3,flush=True)
assert not ((new&~old)&raw).any()
# Check insert seats unchanged within cylindrical screw channels at source resolution.
for xx,yy in v.MOUNTS:
 keep=((x-xx)**2+(y-yy)**2<=1.8**2)&(z<12.25)
 print('insert channel changed',xx,yy,int(((old^new)&keep).sum()),flush=True)
 assert not ((old^new)&keep).any()
np.savez_compressed(P/'simplified.npz',shell=new)
# Export continuous closed mesh at 0.30 mm sampling; subtle original external remeshing unavoidable.
field=ndi.gaussian_filter(new.astype(np.float32),.65)
im=vtk.vtkImageData();im.SetDimensions(*map(int,v.N));im.SetSpacing(H,H,H);im.SetOrigin(*v.ORIGIN);im.GetPointData().SetScalars(numpy_to_vtk(field.ravel(),deep=True))
mc=vtk.vtkFlyingEdges3D();mc.SetInputData(im);mc.SetValue(0,.5);mc.ComputeNormalsOff();mc.Update()
co=vtk.vtkPolyDataConnectivityFilter();co.SetInputConnection(mc.GetOutputPort());co.SetExtractionModeToLargestRegion();co.Update()
clean=vtk.vtkCleanPolyData();clean.SetInputConnection(co.GetOutputPort());clean.Update()
def valid(poly):
 e=vtk.vtkFeatureEdges();e.SetInputData(poly);e.BoundaryEdgesOn();e.NonManifoldEdgesOn();e.FeatureEdgesOff();e.ManifoldEdgesOff();e.Update();return e.GetOutput().GetNumberOfCells()==0
for ratio in [.75,.55,0]:
 if ratio:
  dec=vtk.vtkDecimatePro();dec.SetInputConnection(clean.GetOutputPort());dec.SetTargetReduction(ratio);dec.PreserveTopologyOn();dec.SplittingOff();dec.Update();poly=dec.GetOutput()
 else:poly=clean.GetOutput()
 print('mesh',ratio,poly.GetNumberOfCells(),'valid',valid(poly),flush=True)
 if valid(poly):break
assert valid(poly)
norm=vtk.vtkPolyDataNormals();norm.SetInputData(poly);norm.ConsistencyOn();norm.AutoOrientNormalsOn();norm.SplittingOff();norm.Update();poly=norm.GetOutput()
def write(poly,path):
 wr=vtk.vtkSTLWriter();wr.SetFileName(str(path));wr.SetInputData(poly);wr.SetFileTypeToBinary();wr.Write()
name='batmobile-body-v15-simplified-interior'
write(poly,P/(name+'-assembly.stl'))
t=vtk.vtkTransform();t.Translate(0,0,-poly.GetBounds()[4]);tf=vtk.vtkTransformPolyDataFilter();tf.SetTransform(t);tf.SetInputData(poly);tf.Update();write(tf.GetOutput(),P/(name+'.stl'))
meshcheck(P/(name+'.stl'))
export=raster(P/(name+'-assembly.stl'))
print('export hardware intersect', (export&raw).sum()*H**3,'old', (old&raw).sum()*H**3,flush=True)
print('bounds',poly.GetBounds(),flush=True)
