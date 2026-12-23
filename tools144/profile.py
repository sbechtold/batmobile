import vtk, numpy as np
def rays(p,q):
 pts=vtk.vtkPoints();a.IntersectWithLine(p,q,.000001,pts,vtk.vtkIdList(),vtk.vtkGenericCell())
 return np.array([pts.GetPoint(i) for i in range(pts.GetNumberOfPoints())]).reshape(-1,3)
def read(ver):
 global a
 r=vtk.vtkSTLReader();r.SetFileName(f"out/V{ver}-shell.stl");r.Update()
 a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
 def depth(y,z):
  pts=rays([116,y,z],[94,y,z])
  return pts[:,0].max() if len(pts) else 0.
 return np.array([[[depth(sign*y,z) for y in np.arange(30.037,46,.125)] for z in np.arange(.046,18,.125)] for sign in [-1,1]])
before,after=map(read,[143,144])
optics=before>=108.26
print('Lens and rim rays',optics.sum(),'max absolute shift mm',abs(after-before)[optics].max())
assert abs(after-before)[optics].max()<.0001
changed=abs(before-after)>.0001
print('Rear projection samples changed',changed.sum())
print('Max reflected depth error at revised samples mm',abs(after[0]-after[1])[changed.any(0)].max())
for y in [33,35,39,43]:
 i=int((y-30)*8)
 print('Y',30.037+.125*i,'from Z 1.046 to 17.046 step 1 mm, rear X in mm')
 for ver,d in zip((143,144),(before,after)):print(ver,*d[1,8::8,i].round(3))
