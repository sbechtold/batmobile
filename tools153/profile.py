import vtk,numpy as np
for version in [152,153]:
 r=vtk.vtkSTLReader();r.SetFileName('out/V%d-shell.stl'%version);r.Update()
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(r.GetOutput());loc.BuildLocator()
 def ray(start,end,dim):
  q=vtk.vtkPoints();loc.IntersectWithLine(start,end,.000001,q,vtk.vtkIdList(),vtk.vtkGenericCell())
  return [q.GetPoint(i)[dim] for i in range(q.GetNumberOfPoints())]
 print('V',version,'abs Y / min and max width at Z1 to 10 / crown height')
 for y in [25.6,26.4,27.5,29,31,34,37,39,40.5]:
  widths=[]
  for z in np.arange(1,10.1,.25):
   c=ray([-94,y,z],[-50,y,z],0)
   widths.append(min(t for t in c if t>-72)-max(t for t in c if t<-72))
  h=min(ray([-72.12,y,10],[-72.12,y,35],2))
  print('%5.2f %6.3f %6.3f %6.3f'%(y,min(widths),max(widths),h))
 def width(x,z):return max(ray([x,55,z],[x,0,z],1))
 for z in (3,8,12):
  y=np.array([width(x,z) for x in np.r_[np.arange(-87,-81,.1),np.arange(-63,-57,.1)]])
  print('Back wall at Z',z,'min/max |Y|',np.round([min(y),max(y)],5))
 for z in [6.5,7,8,9]:
  y=np.array([width(x,z) for x in np.arange(-55.5,-46,.1)])
  print('Behind arch Z',z,'largest outward reversal (mm)',round(max(y-np.minimum.accumulate(y)),5))
