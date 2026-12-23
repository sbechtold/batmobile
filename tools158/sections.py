import vtk,numpy as np
def reader(path):
 r=vtk.vtkSTLReader();r.SetFileName(path);r.Update()
 a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
 def ray(y,z):
  p=vtk.vtkPoints();a.IntersectWithLine([-120,y,z],[-76,y,z],1e-7,p,vtk.vtkIdList(),vtk.vtkGenericCell())
  return sorted([-p.GetPoint(j)[0] for j in range(p.GetNumberOfPoints())],reverse=True)
 return ray
if __name__=='__main__':
 for ver in [157,158]:
  f=reader('out/V%d-shell.stl'%ver)
  for z in [.15,1,2,3,4,6,8,10,12,14,16,18,21,24,26,28]:
   print(ver,z,' '.join('%.2f'%f(y,z)[0] for y in range(18)))
