import vtk,numpy as np,sys
r=vtk.vtkSTLReader();r.SetFileName('out/V'+sys.argv[1]+'-shell.stl');r.Update()
a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
def ray(x,y):
 pts=vtk.vtkPoints();a.IntersectWithLine([x,y,60],[x,y,0],.000001,pts,vtk.vtkIdList(),vtk.vtkGenericCell())
 return np.array(sorted([pts.GetPoint(i)[2] for i in range(pts.GetNumberOfPoints())],reverse=True))
# Measure unwanted upward steps as the strip falls away from the sill.
rise=[];variation=[]
for x in np.arange(-9,24.01,.25):
 y0=22.3498-.0033*max(0,x-8)**2
 if x<-1.8:
  from build import dist
  from scipy.optimize import brentq
  y0=brentq(lambda y:dist(x,y),14,24)
 yy=np.arange(y0+.63,min(26,y0+3.63),.05)
 z=np.array([ray(x,y)[0] for y in yy])
 rise.append(np.max(z-np.minimum.accumulate(z)))
 variation.append(np.abs(np.diff(z,2)).sum()/.05)
 if x in [-8,-6,0,6,10,16,20,24]:print('X',x,'max upturn mm',round(rise[-1],4),'total slope variation',round(variation[-1],3))
print('V'+sys.argv[1],len(rise),'sections, maximum upturn mm',round(max(rise),4),'average total slope variation',round(np.mean(variation),4))
