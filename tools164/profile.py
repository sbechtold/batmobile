from records import *
for i in [163,164]:
 p=pts(records('out/V%d-shell.stl'%i)).reshape(-1,3)
 x,y,z=p.T
 for side in [-1,1]:
  reach=[-x[(x<-93)&(abs(y-side*u)<.075)].min() for u in range(16)]
  print(i,side,'plan reach at 1 mm stations',np.round(reach,3))
  assert np.all(np.diff(reach)<0)
