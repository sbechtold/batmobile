import vtk,numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
P=Path(__file__).resolve().parent
def read(f):
 r=vtk.vtkSTLReader();r.SetFileName(str(f));r.Update();print(f.name,r.GetOutput().GetBounds(),flush=True);return r.GetOutput()
s=read(P.parent/'out/batmobile-drive-clearance-body-v6-assembly.stl')
c=read(P.parent/'sliver-v11/batmobile-front-drive-chassis-v9-no-sliver-assembly.stl')
def lines(m,z):
 pl=vtk.vtkPlane();pl.SetOrigin(0,0,z);pl.SetNormal(0,0,1);a=vtk.vtkCutter();a.SetInputData(m);a.SetCutFunction(pl);a.Update();b=vtk.vtkStripper();b.SetInputConnection(a.GetOutputPort());b.Update();p=b.GetOutput()
 return [np.array([p.GetPoint(p.GetCell(i).GetPointId(j)) for j in range(p.GetCell(i).GetNumberOfPoints())]) for i in range(p.GetNumberOfCells())]
fig,axs=plt.subplots(2,3,figsize=(15,10))
for z,ax in zip([3.2,5.0,6.3,6.65,8,10],axs.flat):
 for mesh,color in [(s,'blue'),(c,'orange')]:
  for a in lines(mesh,z):ax.plot(a[:,1],a[:,0],c=color,lw=1.3)
 ax.set_xlim(-36,36);ax.set_ylim(-119,-83);ax.set_aspect('equal');ax.grid();ax.set_title('z='+str(z))
fig.savefig(P/'sections.png',dpi=120)
for z in [6.45,6.5,6.65,7.0]:
 ls=lines(s,z)
 print('z',z)
 for yy in np.arange(0,34.1,1):
  vals=[]
  for a in ls:
   for u,v in zip(a[:-1],a[1:]):
    if min(u[1],v[1])<=yy<max(u[1],v[1]):
     vals.append(u[0]+(v[0]-u[0])*(yy-u[1])/(v[1]-u[1]))
  print('%g:%.1f'%(yy,min(vals)) if vals else '%g:NA'%yy,end=' ')
 print()
