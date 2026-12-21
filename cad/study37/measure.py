side=[(201,952),(250,913),(320,863),(370,836),(410,819),(429,807),(550,805),(750,806),(855,808),(910,752),(968,739),(1125,708),(1158,700),(1175,676),(1204,674),(1250,683),(1335,719),(1410,701),(1510,675),(1610,660),(1700,657),(1737,660),(1766,683)]
from pathlib import Path
import numpy as np
d=Path('build/m37')
v=np.memmap(d/'shell.stl',dtype=[('n','f4',3),('v','f4',(3,3)),('tag','u2')],mode='r',offset=84)['v']
a=np.full((3,960),-100.)
for i in range(0,len(v),50000):
 b=v[i:i+50000].reshape(-1,3)
 for k,m in enumerate((b,b[abs(b[:,1]-2)<.14],b[b[:,1]>22])):
  np.maximum.at(a[k],((m[:,0]+120)*4).astype(int),m[:,2])
xs=np.arange(960)*.25-119.875
def height(x,k=0):return np.interp(x,xs,a[k])
print('Hood and fender at front axle',height(-72.12,1),height(-72.12,2))
assert abs(height(-72.12,1)-height(-72.12,2))<.15
print('Photo landmarks in mm using the wheelbase. X / reference / model')
points=[]
for u,y in side:
 x=(u-457)*139/980-72.12
 z=(1035-y)*139/980
 print('%.2f %.2f %.2f'%(x,z,height(x)))
 points.append('%.2f,%.2f'%(860+6.88*(x+1),227.5+6.88*(29-z)))
(d/'trace.txt').write_text(' '.join(points))
