"""Feasibility only. Move the drive to the rear on a virtual plate."""
from pathlib import Path
import numpy as np,vtk
from vtk.util.numpy_support import vtk_to_numpy
P=Path(__file__).resolve().parents[1]
x=np.arange(-120,120,.25)+.125;y=np.arange(-50,50,.25)+.125;z=np.arange(0,62,.25)+.125
b=np.load('build/m30/shell.npz')['shell']
ceiling=np.where(b.any(0),z[b.argmax(0)],99)
for name,xx,yy,w,l,top in [('forward battery',-30,0,27,54,24.5),('present battery',22,0,27,54,24.5)]:
 m=(abs(x-xx)<l/2)&(abs(y[:,None]-yy)<w/2)
 print(name,'minimum shell gap mm',ceiling[m].min()-top)
for path in [*sorted((P/'rev7/cleanup-v10').glob('*visual.stl')),*sorted((P/'rev6/out').glob('motor-strap-*-assembly.stl')),P/'rev7/cleanup-v10/front-drive-one-piece-cover-v8-flange-relief-assembly.stl',P/'rev5/out/front-drive-compound-gear-test-assembly.stl',P/'rev7/bicone-v8/front-axle-bicone-gear-v8-tight-assembly.stl']:
 r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update()
 a=vtk_to_numpy(r.GetOutput().GetPoints().GetData()).astype(float)
 a[:]=a*[-1,-1,1]+[-5.24,0,5.125]
 i,j=np.floor((a[:,:2]+[120,50])*4).astype(int).T
 print(path.name,'bounds',a.min(0).round(2),a.max(0).round(2),'min vertex gap',round(min(ceiling[j,i]-a[:,2]),2))
 if 'motor-strap-1' in path.name:
  for dx in (3,5,7,9):
   print('bridge shift',dx,'min vertex gap',round(min(ceiling[j,i+4*dx]-a[:,2]),2))
