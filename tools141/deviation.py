# Compare each version to V139 away from the ridge using the same diagonal rays.
import numpy as np,vtk
from body import line
def sample(ver):
 r=vtk.vtkSTLReader()
 r.SetFileName('out/V%d-shell.stl'%ver)
 r.Update()
 loc=vtk.vtkStaticCellLocator()
 loc.SetDataSet(r.GetOutput())
 loc.BuildLocator()
 def read(x,d):
  w=float(line(x))+d
  p=vtk.vtkPoints()
  loc.IntersectWithLine([x,53,53-w],[x,40,40-w],1e-6,p,vtk.vtkIdList(),vtk.vtkGenericCell())
  assert p.GetNumberOfPoints()
  return p.GetPoint(0)[1]
 return np.array([[read(x,d) for d in [-3,-2,-1,1,2,3]] for x in np.arange(42,94,.5)])
base=sample(139)
for v in [140,141]:
 diff=sample(v)-base
 for part,s in [('upper',diff[:,:3]),('lower',diff[:,3:]),('tail X85+',diff[86:])]:
  print('V',v,part,'RMS Y change from V139 in mm',round(np.sqrt(np.mean(s*s)),4),'maximum',round(np.max(abs(s)),4))
