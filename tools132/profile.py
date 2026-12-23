import vtk, numpy as np
r=vtk.vtkSTLReader();import sys;r.SetFileName("out/V"+sys.argv[1]+"-shell.stl");r.Update()
a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
def rays(p,q):
 pts=vtk.vtkPoints();a.IntersectWithLine(p,q,.000001,pts,vtk.vtkIdList(),vtk.vtkGenericCell())
 return np.array([pts.GetPoint(i) for i in range(pts.GetNumberOfPoints())]).reshape(-1,3)
print('V'+sys.argv[1],'shoulder top height (mm)')
for y in [35,40,45]:
 x=np.arange(32 if y<45 else 36,81,4)
 z=np.array([rays([i,y,60],[i,y,0])[0,2] for i in x])
 print('Y',y,'X',x[0],'to',x[-1],'step 4',np.round(z,2))
print('Arch crown Z by depth')
for y in [40,44,45,46,47,48]:
 print(y,round(rays([66.875,y,12],[66.875,y,45])[0,2],4))
