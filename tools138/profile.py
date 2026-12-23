import vtk, numpy as np
r=vtk.vtkSTLReader();import sys;r.SetFileName("out/V"+sys.argv[1]+"-shell.stl");r.Update()
a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
def rays(p,q):
 pts=vtk.vtkPoints();a.IntersectWithLine(p,q,.000001,pts,vtk.vtkIdList(),vtk.vtkGenericCell())
 return np.array([pts.GetPoint(i) for i in range(pts.GetNumberOfPoints())]).reshape(-1,3)
F=np.array([1.25,1,0])/np.hypot(1.25,1);D=np.array([1,-1.25,0])/np.hypot(1.25,1)
def scan(u,z):
 p=np.array([27.07,40*sign,z])+u*F
 return (rays(p-2*D,p+12*D)-p)@D
from body import starts
for sign in (1,-1):
 D[1]=sign*abs(D[1])*-1
 F[1]=sign*abs(F[1])
 depths=np.array([scan(0,z)[0] for z in np.arange(.91,17.97,.01)])
 edges=np.where(np.diff((depths>1).astype(int))!=0)[0]*.01+.915
 print('Side',sign,'centerline opening limits at 1 mm depth',edges.round(3))
 assert len(edges)==12
 assert np.allclose(np.diff(edges.reshape(6,2).mean(1)),2.87,atol=.011)
 for i in range(6):
  hits=[scan(u,16.58-2.87*i+.22) for u in np.linspace(starts[i]+.5,7.27,81)]
  assert all(abs(h[0]-2.46)<.001 for h in hits)
  minimum=min(np.min(h[h>h[0]+.00001])-h[0] if np.any(h>h[0]+.00001) else 12-h[0] for h in hits)
  print('Slot',i+1,'minimum sampled backing along cut axis mm',round(minimum,3))
  assert minimum>3.9
