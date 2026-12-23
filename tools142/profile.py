import vtk, numpy as np
r=vtk.vtkSTLReader();import sys;r.SetFileName("out/V"+sys.argv[1]+"-shell.stl");r.Update()
locator=vtk.vtkStaticCellLocator();locator.SetDataSet(r.GetOutput());locator.BuildLocator()
def rays(p,q):
 pts=vtk.vtkPoints();locator.IntersectWithLine(p,q,.000001,pts,vtk.vtkIdList(),vtk.vtkGenericCell())
 return np.array([pts.GetPoint(i) for i in range(pts.GetNumberOfPoints())]).reshape(-1,3)
from body import line,edge
def section(x,offset):
 w=line(x)+offset
 return rays([x,53,53-w],[x,40,40-w])[0,1]
xs=np.arange(42,93.01,.25)
y=np.array([section(x,0) for x in xs])
z=y-line(xs)
err=abs(y-edge(xs))
print('V'+sys.argv[1],'samples',len(y),'max Y error from design in mm',err.max())
print('Peak height',z.max(),'at X',xs[z.argmax()])
print('RMS second difference of Z over 0.25 mm steps',np.mean(np.diff(z,2)**2)**.5)
angles=[]
for x,m in zip(xs,y):
 a,b=section(x,-.65),section(x,.65)
 angles.append(np.degrees(np.arctan2(m-a,.65-m+a)-np.arctan2(b-m,.65-b+m)))
angles=np.array(angles)
for l,h in [(42,55),(55,75),(75,85),(85,93)]:
 v=angles[(xs>=l)&(xs<=h)]
 print('X',l,h,'turn across crease (degrees) min, mean, max',np.round([v.min(),v.mean(),v.max()],2))
if sys.argv[1]=='142':
 assert angles.min()>14 and err.max()<.08
# A second ridge makes the tangent reverse direction before the main fold.
for name,start,end in [('upper',-3.5,0),('lower',0,3.5)]:
 curves=np.array([[section(x,d) for d in np.arange(start,end+.01,.5)] for x in np.arange(62,82.01,.5)])
 m=np.diff(curves,axis=1)*2
 theta=np.rad2deg(np.arctan2(m,1-m))
 back=np.maximum(np.diff(theta,axis=1),0).sum(axis=1)
 print(name,'average and peak cumulative reverse turn in degrees',round(np.mean(back),3),round(np.max(back),3))
