"""Measure opposing faces using vertical rays, including very thin regions."""
from pathlib import Path
import numpy as np,vtk
from scipy.ndimage import gaussian_filter1d
def test(rev):
 r=vtk.vtkSTLReader();r.SetFileName('build/m%d/shell.stl'%rev);r.Update()
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(r.GetOutput());loc.BuildLocator()
 cell=vtk.vtkGenericCell()
 def hit(x,y,reverse=False):
  a=[x,y,60];b=[x,y,29]
  if reverse:a,b=b,a
  pos=[0.]*3
  assert loc.IntersectWithLine(a,b,1e-7,vtk.mutable(0.),pos,[0.]*3,vtk.mutable(0),vtk.mutable(0),cell)
  return pos[2]
 t=[(hit(x,y)-hit(x,y,True),x,y) for x in np.arange(-44,-33.99,.25) for y in np.arange(-17,17.01,.25)]
 print('V%d minimum vertical section over clip, mm'%rev,*map(float,min(t)),flush=True)
 heights=np.array([[hit(x,y) for x in np.arange(-76,-23.99,.25)] for y in [-10,-6,-3,3,6,10]])
 residual=heights-gaussian_filter1d(heights,5,axis=1)
 print('RMS short-wave hood variation mm',float(np.sqrt(np.mean(residual[:,10:-10]**2))))
 if rev==32:assert min(t)[0]>2
for rev in [31,32]:test(rev)
