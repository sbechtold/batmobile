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
a=np.load(P/'v16-mask.npz')['shell']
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
name='batmobile-body-v16-smooth-rear'
write(poly,P/(name+'-assembly.stl'))
t=vtk.vtkTransform();t.Translate(0,0,-poly.GetBounds()[4]);tf=vtk.vtkTransformPolyDataFilter();tf.SetTransform(t);tf.SetInputData(poly);tf.Update();write(tf.GetOutput(),P/(name+'.stl'))
print('complete',flush=True)
