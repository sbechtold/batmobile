from pathlib import Path
import sys,shutil,math
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'rev4'))
from voxel_shell import *
import build_drive as d
shell=np.load(W/'shell-wall2mm.npz')['shell']
def raster(path):
 r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update();p=r.GetOutput()
 b=np.array(p.GetBounds()).reshape(3,2).T
 shutil.copy(path,W/'components'/path.name)
 sl,m=materialize(dict(bounds=b.tolist(),file=path.name));full=np.zeros(SHAPE,bool);full[sl]=m
 return full
ch=raster(d.F/'batmobile-front-drive-chassis-v4-assembly.stl')
g1=raster(d.F/'front-drive-compound-gear-test-assembly.stl');g2=raster(d.F/'front-axle-bevel-gear-test-assembly.stl')
def check(name,m1,m2):
 vox=m1&m2;n=int(vox.sum()); print(name,round(n*H**3,2),'mm3')
 if n:
  k,j,i=np.where(vox); print('bounds',[(float(a.min()),float(a.max())) for a in [X[i],Y[j],Z[k]]])
check('shell-chassis',shell,ch)
check('shell-g1',shell,g1);check('shell-g2',shell,g2)
check('chassis-g1',ch,g1);check('chassis-g2',ch,g2);check('g1-g2 phase0',g1,g2)
def cylinder_x(x0,x1,y,z,r):
 return ((Y[None,:,None]-y)**2+(Z[:,None,None]-z)**2<=r*r)&((X[None,None,:]>=x0)&(X[None,None,:]<=x1))
motor=cylinder_x(d.MFACE,d.MFACE+d.MLEN,d.MY,d.MZ,12)
pin=cylinder_x(d.MFACE-15.5,d.MFACE-9.5,d.MY,d.MZ,7.25)
flange=cylinder_x(d.MFACE-3.2,d.MFACE-2.5,d.MY,d.MZ,7.125)
check('shell-motor',shell,motor);check('chassis-motor',ch,motor);check('shell-pinion',shell,pin);check('chassis-pinion',ch,pin)
check('shell-flange',shell,flange)
