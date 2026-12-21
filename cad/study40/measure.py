side=[(201,952),(250,913),(320,863),(370,836),(410,819),(429,807),(550,805),(750,806),(855,808),(910,752),(968,739),(1125,708),(1158,700),(1175,676),(1204,674),(1250,683),(1335,719),(1410,701),(1510,675),(1610,660),(1700,657),(1737,660),(1766,683)]
from pathlib import Path
import numpy as np
d=Path('build/m40')
v=np.memmap(d/'shell.stl',dtype=[('n','f4',3),('v','f4',(3,3)),('tag','u2')],mode='r',offset=84)['v']
a=np.full((3,960),-100.)
for i in range(0,len(v),50000):
 b=v[i:i+50000].reshape(-1,3)
 for k,m in enumerate((b,b[abs(b[:,1]-2)<.14],b[b[:,1]>22])):
  np.maximum.at(a[k],((m[:,0]+120)*4).astype(int),m[:,2])
xs=np.arange(960)*.25-119.875
def height(x,k=0):return np.interp(x,xs,a[k])
print('Hood and fender at front axle',height(-72.12,1),height(-72.12,2))
assert .4 < height(-72.12,1)-height(-72.12,2) < 1.8
print('Photo landmarks in mm using the wheelbase. X / reference / model')
points=[]
for u,y in side:
 x=(u-457)*139/980-72.12
 z=(1035-y)*139/980
 print('%.2f %.2f %.2f'%(x,z,height(x)))
 points.append('%.2f,%.2f'%(860+6.88*(x+1),227.5+6.88*(29-z)))
(d/'trace.txt').write_text(' '.join(points))
# Compare the existing two-decimal V37 report at the eight canopy landmarks.
before=np.loadtxt('evidence/v37-profile.txt',skiprows=2)[8:16]
new=np.array([height((u-457)*139/980-72.12) for u,y in side[8:16]])
target=np.array([(1035-y)*139/980 for u,y in side[8:16]])
print('Mean absolute height error at 8 cockpit landmarks, mm')
print('V37',round(np.abs(before[:,2]-before[:,1]).mean(),3))
print('V40',round(np.abs(new-target).mean(),3))
assert max(abs(new-target))<1
old=np.loadtxt('evidence/v38-profile.txt',skiprows=2,max_rows=len(side))
measured=np.array([height((u-457)*139/980-72.12) for u,y in side])
print('Mean absolute error at first six nose points, mm')
for version,values in [('V38',old[:,2]),('V40',measured)]:
 print(version,round(abs(values[:6]-old[:6,1]).mean(),3))
assert abs(measured[6:]-old[6:,2]).max()<.02
print('All remaining silhouette landmarks agree within 0.02 mm')
front=float(v[:,:,0].min())
print('Front tip X, front overhang, shell length',front,-72.12-front,float(v[:,:,0].max())-front)
prev=Path('build/m39/shell.stl')
if prev.exists():
 oldmesh=np.memmap(prev,dtype=[('n','f4',3),('v','f4',(3,3)),('tag','u2')],mode='r',offset=84)['v']
 oldtop=np.full(960,-100.)
 for j in range(0,len(oldmesh),50000):
  m=oldmesh[j:j+50000].reshape(-1,3)
  np.maximum.at(oldtop,((m[:,0]+120)*4).astype(int),m[:,2])
 delta=np.abs(a[0]-oldtop)
 print('Peak side elevation change from V39 in 0.25 mm stations',delta.max(),xs[delta.argmax()])
 print('Mean elevation difference',delta[oldtop>0].mean())
 print('Maximum aft of X -25',delta[xs>-25].max())
 assert delta.max()<.2
 poly=' '.join('%.2f,%.2f'%(860+6.88*(x+1),227.5+6.88*(29-z)) for x,z in zip(xs,oldtop) if z>0)
 (d/'old.txt').write_text(poly)
