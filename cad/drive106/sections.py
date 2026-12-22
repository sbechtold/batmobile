import struct, numpy as np
for name in ['V102','V106']:
 v=np.array([t[3:6] for t in struct.iter_unpack('<12fH',open(name+'-axle-14T.stl','rb').read()[84:])])
 print(name)
 for h in [8.15,7.91,7.54,6.25,4.8]:
  u=v[abs(v[:,2]-h)<1e-4,:2]
  r=np.linalg.norm(u,axis=1)
  print(h,'smallest outside vertex radius, tip radius, conservative radial web before facet correction',round(min(r[r>2.6]),4),round(max(r),4),round(min(r[r>2.6])-4.3/np.sqrt(3),4))
