"""Highest intersection at 0.10 mm stations. Positive values breach the outer skin."""
import vtk,numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
D=Path('build/m92')
x=np.arange(-540,0)/10+.05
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
old=scan('build/m91/Batmobile-V91-exterior-proof.stl',3)
new=scan('build/m93/Batmobile-V93-height-study.stl',3)
for name in ['motor-can','strap-motor1','strap-motor0','strap-clip']:
 a=scan(D/'parts'/(name+'.stl'))
 print(name,'min vertical budget before / after',np.nanmin(old-a),np.nanmin(new-a))
 assert np.nanmin(new-a)>2.5
