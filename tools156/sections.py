import vtk,numpy as np
def reader(path):
 r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update()
 a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
 def ray(deg,z):
  t=np.deg2rad(deg)
  n=np.array([-np.cos(t),np.sin(t),0.]);c=np.array([-93.,23.,z])
  p=vtk.vtkPoints();a.IntersectWithLine(c+n*29,c+n*11,.0000001,p,vtk.vtkIdList(),vtk.vtkGenericCell())
  if not p.GetNumberOfPoints():return 0.
  return (np.array(p.GetPoint(0))-c)@n
 return ray
if __name__=='__main__':
 for ver in [155,156]:
  ray=reader('out/V%d-shell.stl'%ver)
  z=np.arange(.9,4.21,.025)
  A=np.arange(-13,55,1)
  h=np.array([[ray(i,j) for j in z] for i in A])
  peak=z[h.argmax(1)]
  print('V%d crest height mm, sampled every degree from -13 through 54 at Z pitch 0.025'%ver)
  print('min, max',peak.min(),peak.max())
  print('degrees   Z at crest    radial reach    proud of Z4.4')
  for i in range(0,len(A),5):
   print('%4d %12.3f %14.3f %14.3f'%(A[i],peak[i],h[i].max(),h[i].max()-ray(A[i],4.4)))
  if ver==156:assert peak.min()>2.63 and peak.max()<3.26
