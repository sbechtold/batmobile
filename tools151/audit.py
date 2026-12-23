from records import *
import vtk
a,b=map(records,['out/V150-shell.stl','out/V151-shell.stl'])
n=len(np.intersect1d(key(a),key(b),assume_unique=True))
assert np.isin(b[:n].view('V50').ravel(),a.view('V50').ravel()).all()
print(n,'unaltered binary V150 records')
c=b[n:];mir=c.copy()
w=pts(mir)[:,[0,2,1]].copy();w[:,:,1]*=-1
mir[:,12:48]=w.view('u1').reshape(-1,36)
p=pts(c[~np.isin(key(c),key(mir))])
print('Unpaired',len(p),'bounds',p.min((0,1)),p.max((0,1)))
assert p[:,:,2].max()<.031 and p[:,:,0].min()>-55 and abs(p[:,:,1]).max()<32
for version in [150,151]:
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
