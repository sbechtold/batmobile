import vtk, numpy as np
r=vtk.vtkSTLReader();import sys;r.SetFileName("out/V"+sys.argv[1]+"-shell.stl");r.Update()
a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
def rays(p,q):
 pts=vtk.vtkPoints();a.IntersectWithLine(p,q,.000001,pts,vtk.vtkIdList(),vtk.vtkGenericCell())
 return np.array([pts.GetPoint(i) for i in range(pts.GetNumberOfPoints())]).reshape(-1,3)
def span(x):
 return max((p[0,1] if len(p:=rays([x,51,z],[x,42,z])) else 0) for z in np.arange(.25,34,.1))
w=np.array([span(x) for x in range(36,92)])
print('V'+sys.argv[1],'outer width from centerline every mm at X36 to X91',w.round(3))
print('Largest reversal before crest',max(np.maximum.accumulate(w[:31])-w[:31]))
print('Largest reversal after crest',max(w[31:]-np.minimum.accumulate(w[31:])))
if sys.argv[1]=='139':
 assert min(np.diff(w[:31]))>0 and max(np.diff(w[31:]))<0
for sign in [1,-1]:
 for y in [45.85,46.15,46.45,46.75]:
  p=[rays([66.875,y*sign,z],[44,y*sign,z])[0,0] for z in np.arange(3,11,.125)]
  q=[rays([66.875,y*sign,z],[91,y*sign,z])[0,0] for z in np.arange(3,11,.125)]
  print('Y',y*sign,'sidewall X variation from Z3 to 11 (front, rear)',round(np.ptp(p),5),round(np.ptp(q),5))
