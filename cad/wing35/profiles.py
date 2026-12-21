"""Track outer crown above the turbine just off the central groove."""
from pathlib import Path
import numpy as np
for n in (34,35):
 p=Path(f'build/m{n}/shell.stl')
 if not p.exists():continue
 mesh=np.memmap(p,dtype=[('n','f4',3),('v','f4',(3,3)),('tag','u2')],mode='r',offset=84)['v']
 points=[]
 for i in range(0,len(mesh),50000):
  a=mesh[i:i+50000].reshape(-1,3)
  points.append(a[(abs(a[:,1]-2)<.16)&(a[:,2]>33)&(a[:,0]<-22.99)])
 v=np.concatenate(points)
 xs=np.arange(-90,-26)
 h=np.array([v[abs(v[:,0]-x)<.25,2].max() for x in xs])
 print('Body',n,'X and crown height in mm',np.c_[xs,h][::6].round(3))
 print('Total rise, mm',round(float(h[-1]-h[0]),4))
 print('Full elevation range, mm',round(float(np.ptp(h)),4))
 if n==35:assert np.ptp(h)<.09
