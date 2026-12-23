from records import *
for i in [166,167]:
 p=pts(records('out/V%d-shell.stl'%i)).reshape(-1,3)
 x,y,z=p.T
 for side in [-1,1]:
  reach=[-x[(x<-93)&(abs(y-side*u)<.075)].min() for u in range(16)]
  print(i,side,'plan reach at 1 mm stations',np.round(reach,3))
  assert np.all(np.diff(reach)<0)
 # Sample the highest section at the center plane along the cap.
 ix=(abs(y)<.035)&(x<-88)&(x>-93)&(z>31)
 reach=-x[ix]; height=z[ix]
 for a in [88.8,89.5,90.3,91,91.7,92.15]:
  nearby=abs(reach-a)<.11
  print('center crown at',a,'mm',height[nearby].max())
