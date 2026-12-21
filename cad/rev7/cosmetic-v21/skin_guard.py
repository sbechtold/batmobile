# Local purely outward correction on the center hood after measuring exported meshes.
from pathlib import Path
import sys, numpy as np, vtk
from scipy import ndimage as ndi
from vtk.util.numpy_support import vtk_to_numpy
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P.parent));from check import v
old=np.load(P.parent/'fin-rebuild-v20/export-mask.npz')['shell']
new=np.load(P/'export-mask.npz')['shell']
X,Y,Z=v.X,v.Y,v.Z;h=v.H
top=lambda a: np.max(np.where(a,Z[:,None,None],-99),axis=0)
ot,nt=top(old),top(new)
sel=(X[None,:]>-96)&(X[None,:]<-25)&(abs(Y[:,None])<15)&(nt>24)
need=np.zeros(nt.shape,dtype=np.float32)
for j,i in zip(*np.where(sel)):
 def skin(a):
  m=np.flatnonzero(a[:,j,i]); gaps=np.flatnonzero(np.diff(m)>1)
  return (len(m)-(gaps[-1]+1 if len(gaps) else 0))*h if len(m) else 0
 before,after=skin(old),skin(new)
 target=min(2.1,before)
 if after<target-.05:need[j,i]=target-after+.18
print('hood guard columns',np.count_nonzero(need),'max outward addition mm',need.max(),flush=True)
# Smoothly spread the strictly positive correction. Preserve cavity, axle and seating surfaces.
amount=np.maximum(need,ndi.gaussian_filter(ndi.maximum_filter(need,size=5),2.2))
amount*=sel
name='batmobile-body-v21-cosmetic-refinement'
r=vtk.vtkSTLReader();r.SetFileName(str(P/(name+'-assembly.stl')));r.Update();poly=r.GetOutput()
pp=vtk_to_numpy(poly.GetPoints().GetData())
ix=(pp[:,0]-X[0])/h;iy=(pp[:,1]-Y[0])/h
zz=ndi.map_coordinates(nt,[iy,ix],order=1,mode='nearest')
delta=ndi.map_coordinates(amount,[iy,ix],order=1,mode='nearest')
w=np.clip((pp[:,2]-zz+1.3)/.9,0,1);w=w*w*(3-2*w)
# Top surface only, blend toward zero 1.3 mm below top, never translate lower skin.
pp[:,2]+=delta*w*(pp[:,2]>24)
poly.GetPoints().Modified();poly.Modified()
def write(p,path):
 wr=vtk.vtkSTLWriter();wr.SetFileName(str(path));wr.SetInputData(p);wr.SetFileTypeToBinary();wr.Write()
write(poly,P/(name+'-assembly.stl'))
t=vtk.vtkTransform();t.Translate(0,0,-poly.GetBounds()[4]);f=vtk.vtkTransformPolyDataFilter();f.SetTransform(t);f.SetInputData(poly);f.Update();write(f.GetOutput(),P/(name+'.stl'))
