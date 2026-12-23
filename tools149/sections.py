import vtk,numpy as np,sys
r=vtk.vtkSTLReader();r.SetFileName('out/V149-shell.stl');r.Update()
a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
def ray(x,y):
 pts=vtk.vtkPoints();a.IntersectWithLine([x,y,60],[x,y,0],.000001,pts,vtk.vtkIdList(),vtk.vtkGenericCell())
 return np.array(sorted([pts.GetPoint(i)[2] for i in range(pts.GetNumberOfPoints())],reverse=True))
from build import Y,slot,baseheight,dist
def depth(x,y):
 return baseheight(x,y)-np.array([ray(i,j)[0] for i,j in zip(x,y)])
c,h=slot(Y)
d=depth(c,Y)
print('abs Y, center X, opening length, center depth, rear edge to windshield seam (mm)')
for row in zip(Y,c,2*h+.664,d,dist(c+h+.332,Y)):print(' '.join('%.4f'%v for v in row))
print('pitch',np.diff(Y).mean(),'nominal top land',np.diff(Y).min()-.664)
assert abs(d-.94).max()<.015
for y in (Y[:-1]+Y[1:])/2:
 x=np.linspace(-20.8,-9,120)
 x=x[dist(x,y)>.67]
 err=abs(depth(x,np.full_like(x,y))).max()
 print('web level deviation at %.2f mm: %.5f mm'%(y,err))
 assert err<.035
