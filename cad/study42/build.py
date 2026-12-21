"""Clean-room body. All inputs are section stations or mechanical datums."""
import numpy as np, vtk, ctypes, sys
from vtk.util.numpy_support import numpy_to_vtk,vtk_to_numpy
from scipy.interpolate import CubicSpline
from pathlib import Path
D=Path('build/m42')
h=float(sys.argv[1])
x=np.arange(round(240/h)+1)*h-120
y=np.arange(round(52/h)+1)*h
z=np.arange(round(62/h)+1)*h+.017
def curve(seq):
 a,b=np.array(seq).T
 return CubicSpline(a,b,bc_type='natural')(x.clip(a[0],a[-1]))
# Shoulder heights, plan half widths, crown heights and fin ridge
w=curve([(-118,24),(-114,31),(-106,37),(-92,41.4),(-73,44.7),(-54,41.6),(-27,36),(-5,32.7),(10,32.1),(22,34),(37,44.4),(52,47.1),(68,49.3),(84,46.2),(96,40.9),(105,39.6),(110,34)])
s=curve([(-118,11),(-108,18.8),(-96,26),(-84,30.2),(-72,32.6),(-50,31.25),(-19,30.8),(0,31.8),(23,36.6),(47,43.2),(63,44.5),(76,42.9),(91,36.7),(103,27.6),(111,18)])
# Limit the new shoulder stations to the nose.
u=np.clip((-x-61)/12,0,1)
u=u*u*(3-2*u)
s+=u*(curve([(-120,1),(-108.5,12.15),(-101.48,17.33),(-91.55,24.40),(-84.46,28.3),(-78,30.48),(-72,31.52),(-61,32.05)])-s)
# Maintain the shoulder silhouette across the rolled intake edge.
s+=.34*np.exp(-((x+82.25)/2.15)**2)
w+=u*(curve([(-114,24),(-108,31),(-103,36),(-93,40),(-77,43.7),(-67,44)])-w)
# Level longitudinal crown. The slant belongs to the windshield only.
c=np.full_like(x,32.65)
roof=curve([(-26,41.5),(-14,43.3),(-8,44.5),(15,48),(26,49),(39,48),(64,42),(85,35),(104,26),(111,21)])
fin=curve([(12,29),(34,38.8),(55,47.4),(81,53.9),(102,56.5),(113,56.2),(118,54.8)])
# Plate recess follows the existing chassis polygon with radial clearance.

a=[(-87,13),(-89,16),(-99.5,19),(-99.5,27.5),(-91,27.5),(-86,20),(-55,20),(-48,25),(51,25),(56,23),(80,23),(86,28),(98,28)]
poly=a+[(i,-j) for i,j in a[::-1]]
X,Y=np.meshgrid(x,y,indexing='ij')
dist=np.full(X.shape,999.)
inside=np.zeros_like(X,dtype=bool)
for (u,v),(e,f) in zip(poly,poly[1:]+poly[:1]):
 dx,dy=e-u,f-v
 t=np.clip(((X-u)*dx+(Y-v)*dy)/(dx*dx+dy*dy),0,1)
 dist=np.minimum(dist,np.hypot(X-u-t*dx,Y-v-t*dy))
 if dy:inside^=((v>Y)!=(f>Y))&(X<u+(Y-v)*dx/dy)
plate=np.where(inside,-dist,dist)
data=np.array([x,w,s,c,roof,fin],dtype='d').T.copy()
field=np.empty((len(x),len(y),len(z)),dtype='f')
lib=ctypes.CDLL(str((D/'body.so').resolve()))
lib.generate(*field.shape,ctypes.c_double(h),*[ctypes.c_void_p(v.ctypes.data) for v in [data,plate,field]],int(sys.argv[2]))
print('field',field.shape,flush=True)
vol=vtk.vtkImageData();vol.SetDimensions(len(z),2*len(y)-1,len(x));vol.SetSpacing(h,h,h);vol.SetOrigin(.017,-y[-1],-120)
full=np.concatenate([field[:,1:][:,::-1],field],1)
del field
vol.GetPointData().SetScalars(numpy_to_vtk(full.ravel(),deep=False))
f=vtk.vtkFlyingEdges3D();f.SetInputData(vol);f.ComputeNormalsOff();f.SetValue(0,.00073);f.Update()
# swap X and Z and reverse handedness (field is negative inside)
m=f.GetOutput();v=vtk_to_numpy(m.GetPoints().GetData());v[:]=v[:,::-1].copy()
# Discard enclosed sub-grid pockets left by blade intersections.
cc=vtk.vtkPolyDataConnectivityFilter();cc.SetInputData(m);cc.SetExtractionModeToLargestRegion();cc.Update()
clean=vtk.vtkCleanPolyData();clean.SetInputConnection(cc.GetOutputPort());clean.Update();m=clean.GetOutput()
sm=vtk.vtkWindowedSincPolyDataFilter();sm.SetInputData(m);sm.SetNumberOfIterations(18);sm.SetPassBand(.12);sm.NormalizeCoordinatesOn();sm.Update()
out=sm.GetOutput()
v=vtk_to_numpy(out.GetPoints().GetData())
# Correct the measured constant response of the 18-pass VTK 9.3 filter.
center=np.array(m.GetCenter())
v[:]=center+(v-center)/.998668289
v[v[:,2]<3.055,2]=3
print(v.min(0),v.max(0),len(v),flush=True)
for name,offset in [('shell.stl',0),]:
 v[:,2]-=offset;out.Modified()
 writer=vtk.vtkSTLWriter();writer.SetFileName(str(D/name));writer.SetInputData(out);writer.SetFileTypeToBinary();writer.Write()
