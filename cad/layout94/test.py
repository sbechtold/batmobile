"""Rigid-body rearrangement of the V92 reference parts. No production changes."""
import numpy as np
from pathlib import Path
D=Path('build/m94')
src=Path('build/m92/parts')
dtype=np.dtype('3f4,(3,3)f4,u2')
for p in sorted(src.glob('*.stl')):
 n=p.stem
 if n=='plate':continue
 a=np.fromfile(p,dtype,offset=84)
 v=a['f1']
 if n.startswith(('gear','motor','cover','strap-motor','strap-clip','M2-cover','M2-motor','M2-locator','battery','strap-battery','M2-bat')):
  dz=0 if n.startswith(('battery','strap-battery','M2-bat')) else 2.125
  v[:]=v*[-1,-1,1]+[-5.24,0,dz]
  a['f0'][:]*=[-1,-1,1]
 elif n.startswith('switch'):
  v[:]=v[:,:,[1,0,2]]*[-1,1,1]+[-61,-80,0]
  a['f0'][:]=a['f0'][:,[1,0,2]]*[-1,1,1]
 with (D/p.name).open('wb') as out:
  out.write(bytes(80)+len(a).to_bytes(4,'little'))
  a.tofile(out)
import vtk,numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
D=Path('build/m94')
x=np.arange(-660,730)/10+.05
y=np.arange(-230,230)/10+.05
def scan(path,dz=0):
 r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update()
 a,b,c,d,_,_=r.GetOutput().GetBounds()
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(r.GetOutput());loc.BuildLocator()
 t=vtk.mutable(0.);sub=vtk.mutable(0);cell=vtk.mutable(0);hit=[0.]*3
 z=np.full((len(y),len(x)),np.nan)
 for i in np.flatnonzero((x>=a)&(x<=b)):
  for j in np.flatnonzero((y>=c)&(y<=d)):
   if loc.IntersectWithLine((x[i],y[j],60),(x[i],y[j],0),1e-7,t,hit,[0.]*3,sub,cell):z[j,i]=hit[2]+dz
 return z
roof=scan('build/m91/Batmobile-V91-exterior-proof.stl',3)
for p in sorted(D.glob('*.stl')):
 if p.name.startswith(('Tire','Rim','shaft','cap','M2-body','M2-hub','M2-cap')):continue
 a=scan(p)
 j,i=np.unravel_index(np.nanargmin(roof-a),roof.shape)
 print(p.stem,'min outer skin budget mm, X, Y, roof Z, part Z',np.round([roof[j,i]-a[j,i],x[i],y[j],roof[j,i],a[j,i]],3),flush=True)
