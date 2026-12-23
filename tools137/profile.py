import vtk, numpy as np
r=vtk.vtkSTLReader();import sys;r.SetFileName("out/V"+sys.argv[1]+"-shell.stl");r.Update()
a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
def rays(p,q):
 pts=vtk.vtkPoints();a.IntersectWithLine(p,q,.000001,pts,vtk.vtkIdList(),vtk.vtkGenericCell())
 return np.array([pts.GetPoint(i) for i in range(pts.GetNumberOfPoints())]).reshape(-1,3)
def top(x,y):
 return rays([x,y,52],[x,y,0])[0,2]
print('V'+sys.argv[1],'shoulder sag below straight chords (mm)')
for x in range(31,39):
 y=np.arange(36.,42.51,.25)
 z=np.array([top(x,u) for u in y])
 print('X',x,'maximum sag',round(max(np.linspace(z[0],z[-1],len(z))-z),4),'height at Y39',round(z[12],3))
for y in range(37,46):
 xs=np.arange(1.25*y-22.93+1.5,42.01,.25)
 z=np.array([top(x,y) for x in xs])
 print('Y',y,'minimum quarter-mm rise',round(np.diff(z).min(),4),'maximum sag',round(max(np.linspace(z[0],z[-1],len(z))-z),4))
