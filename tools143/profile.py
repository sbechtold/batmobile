import vtk, numpy as np
r=vtk.vtkSTLReader();import sys;r.SetFileName("out/V"+sys.argv[1]+"-shell.stl");r.Update()
a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
def rays(p,q):
 pts=vtk.vtkPoints();a.IntersectWithLine(p,q,.000001,pts,vtk.vtkIdList(),vtk.vtkGenericCell())
 return np.array([pts.GetPoint(i) for i in range(pts.GetNumberOfPoints())]).reshape(-1,3)
for sign in (1,-1):
 for lo,hi in [(36.6,49.7),(84,98)]:
  for z in [.05,.25,.5,.8]:
   x=np.arange(lo,hi,.05)
   y=np.array([sign*rays([k,sign*51,z],[k,sign*39,z])[0,1] for k in x])
   print('V'+sys.argv[1],'side',sign,'X',lo,hi,'Z',z,'largest Y step per .05 mm, RMS second difference', round(np.max(abs(np.diff(y))),4),round(np.mean(np.diff(y,2)**2)**.5,5))
