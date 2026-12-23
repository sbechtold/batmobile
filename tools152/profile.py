from build import *
import vtk
for version in [151,152]:
 r=vtk.vtkSTLReader();r.SetFileName('out/V%d-shell.stl'%version);r.Update()
 a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
 def crest(x):
  p=vtk.vtkPoints()
  a.IntersectWithLine([x,B(x)+2,T(x)+2],[x,B(x)-3,T(x)-3],.000001,p,vtk.vtkIdList(),vtk.vtkGenericCell())
  return max(p.GetPoint(i)[2] for i in range(p.GetNumberOfPoints()))
 xx=np.linspace(-110.5,-103,76)
 z=np.array([crest(x) for x in xx])
 print(version,'crest Z from X -110.5 to -103 every 0.10 mm')
 print(np.round(z,5))
 print('RMS second difference (mm)',np.mean(np.diff(z,2)**2)**.5,'minimum rise',np.diff(z).min())
