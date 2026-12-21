"""Continuous outer hood surface. Replaces localized skin-guard ridges with one broad, smooth crown."""
from pathlib import Path
import sys,numpy as np,vtk
from scipy import ndimage as ndi
from vtk.util.numpy_support import vtk_to_numpy
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P.parent));from check import v
old=np.load(P.parent/'fin-rebuild-v20/export-mask.npz')['shell'];new=np.load(P/'export-mask.npz')['shell']
X,Y,Z=v.X,v.Y,v.Z;h=v.H
def top(a):return np.max(np.where(a,Z[:,None,None],-99),axis=0)
ot=top(old);nt=top(new)
valid=ot>17
# Fit a broad surface across the old center hood, smooth at a 2 mm scale.
smooth=ndi.gaussian_filter(np.where(valid,ot,0.),(5.5,7.0))/np.maximum(ndi.gaussian_filter(valid.astype(float),(5.5,7.0)),1e-8)
# Broad thickness reserve rather than discrete raised islands.
target=smooth+.50
name='batmobile-body-v21-cosmetic-refinement'
r=vtk.vtkSTLReader();r.SetFileName(str(P/(name+'-assembly.stl')));r.Update();poly=r.GetOutput()
pp=vtk_to_numpy(poly.GetPoints().GetData());ix=(pp[:,0]-X[0])/h;iy=(pp[:,1]-Y[0])/h
zold=ndi.map_coordinates(ot,[iy,ix],order=1,mode='nearest')
zz=ndi.map_coordinates(nt,[iy,ix],order=1,mode='nearest')
zs=ndi.map_coordinates(target,[iy,ix],order=3,mode='nearest')
def s(t):t=np.clip(t,0,1);return t*t*(3-2*t)
# Exact zero around the turbine, down the sides and at the cabin. Blend near edge.
w=s((pp[:,0]+97)/9)*s((-23-pp[:,0])/8)*s((15-abs(pp[:,1]))/3)
w*=s((pp[:,2]-zz+1.0)/.75)*(pp[:,2]>24)*(zold>22)
delta=np.clip(zs-pp[:,2],-1.5,1.5)
pp[:,2]+=w*delta
poly.GetPoints().Modified();poly.Modified()
def write(p,path):
 wr=vtk.vtkSTLWriter();wr.SetFileName(str(path));wr.SetInputData(p);wr.SetFileTypeToBinary();wr.Write()
write(poly,P/(name+'-assembly.stl'))
t=vtk.vtkTransform();t.Translate(0,0,-poly.GetBounds()[4]);f=vtk.vtkTransformPolyDataFilter();f.SetTransform(t);f.SetInputData(poly);f.Update();write(f.GetOutput(),P/(name+'.stl'))
print('continuous hood correction, vertices moved',np.count_nonzero(w>0),'max shift',np.max(abs(w*delta)),flush=True)
