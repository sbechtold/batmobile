from records import *
import vtk
def sample(ver):
 r=vtk.vtkSTLReader();r.SetFileName('out/V%d-shell.stl'%ver);r.Update()
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(r.GetOutput());loc.BuildLocator()
 def ray(y,z):
  p=vtk.vtkPoints()
  loc.IntersectWithLine([-120,y,z],[-98,y,z],1e-7,p,vtk.vtkIdList(),vtk.vtkGenericCell())
  assert p.GetNumberOfPoints()
  return -p.GetPoint(0)[0]
 return np.array([[ray(y,z) for y in np.arange(30,35.01,.05)] for z in [5,6,7,8,9,10,11]])
a,b,c=map(sample,[153,154,155])
for name,m in [('V154',b),('V155',c)]:
 print(name,'outer wrap compared with V153 over Y30 to 35 at Z5 through 11')
 print('Mean absolute X distance and maximum (mm)',abs(m-a).mean(),abs(m-a).max())
 print('Reversals against sweep in 700 intervals',int((np.diff(m,axis=1)>0).sum()))
