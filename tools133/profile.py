import vtk, numpy as np
r=vtk.vtkSTLReader();import sys;r.SetFileName("out/V"+sys.argv[1]+"-shell.stl");r.Update()
a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
def rays(p,q):
 pts=vtk.vtkPoints();a.IntersectWithLine(p,q,.000001,pts,vtk.vtkIdList(),vtk.vtkGenericCell())
 return np.array([pts.GetPoint(i) for i in range(pts.GetNumberOfPoints())]).reshape(-1,3)
print('V'+sys.argv[1],'shoulder sections in mm')
for y in [35,37,39,41,43,45]:
 x=np.arange(max(26,round(1.25*y-21)),53,.5)
 z=np.array([rays([i,y,60],[i,y,0])[0,2] for i in x])
 print('Y',y,'X',x[0],'step 2 heights',z[::4].round(2))
 print('minimum rise per 0.5 mm',round(np.diff(z).min(),4),'RMS second difference',round(np.sqrt(np.mean(np.diff(z,n=2)**2)),4))
