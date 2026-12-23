from records import *
from scipy.interpolate import LinearNDInterpolator
for ver in [166,167]:
 p=pts(records(f'out/V{ver}-shell.stl')).reshape(-1,3)
 x,y,z=p.T
 for sign in [-1,1]:
  # On this section the inner fender wall is a graph over XZ.
  m=(x<-94)&(x>-104)&(y*sign>17)&(y*sign<20.4)&(z>5)&(z<16)
  v=np.unique(p[m],axis=0)
  interp=LinearNDInterpolator(v[:,[0,2]],v[:,1]*sign)
  a,b=np.mgrid[-102:-96:.2,7:13:.2]
  h=interp(a,b)
  assert np.isfinite(h).all()
  print(ver,sign,'RMS of 0.2 mm second differences along inner wall (mm)',np.mean(np.diff(h,n=2,axis=0)**2)**.5)
