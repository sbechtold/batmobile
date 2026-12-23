import vtk,numpy as np
from build import R
for ver in [156,157]:
 reader=vtk.vtkSTLReader();reader.SetFileName('out/V%d-shell.stl'%ver);reader.Update()
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(reader.GetOutput());loc.BuildLocator()
 def sample(d,z):
  theta=np.deg2rad(d)
  v=np.array([-np.cos(theta),np.sin(theta),0])
  c=np.array([-106.,23.,z])
  p=vtk.vtkPoints()
  loc.IntersectWithLine(c+v*(R(d)+1.2),c+v*(R(d)-3.8),1e-7,p,vtk.vtkIdList(),vtk.vtkGenericCell())
  assert p.GetNumberOfPoints()
  return (np.array(p.GetPoint(0))-c)@v
 print('V%d radial sections, mm'%ver)
 heights=[.10,.20,.35,.5,.7,1.,1.4,1.8,2.2,2.8]
 print('degrees',heights)
 for d in [-79,-67,-60,-53,-47,-41,-37,-30,-20,-10,0,20,40,60,80,100,110,120,125,128,130,132]:
  print(d,' '.join('%.3f'%sample(d,z) for z in heights))
 D=np.arange(-78,128,.25)
 for z in [.16,.3,.55,.8,1.2]:
  r=np.array([sample(d,z) for d in D])
  v=np.c_[-np.cos(np.deg2rad(D))*r,np.sin(np.deg2rad(D))*r]
  direction=np.unwrap(np.arctan2(*np.diff(v,axis=0).T))
  print('Z',z,'RMS change of direction between segments (degrees)',round(np.mean(np.degrees(np.diff(direction))**2)**.5,3))
