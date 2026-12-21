from validate import *
for xx in [-39,-15,6,38]:
 print('x',xx)
 for zz in np.arange(6.65,14.5,.6):
  sl=s[np.argmin(abs(Z-zz))][:,abs(X-xx)<3.6]
  a=sl.any(axis=1)
  yt=Y[(Y>0)&a];yb=Y[(Y<0)&a]
  print(round(zz,2),round(float(yb.max()),2) if len(yb) else 99,round(float(yt.min()),2) if len(yt) else 99)
