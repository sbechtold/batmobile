import sys,numpy as np
from pathlib import Path
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P.parent));from check import v
ox=np.load(P.parent/'fin-rebuild-v20/export-mask.npz')['shell'];nx=np.load(P/'export-mask.npz')['shell']
x=v.X[None,None,:];y=v.Y[None,:,None];z=v.Z[:,None,None]
diff=ox^nx
regions={'seating plane z<=8.5': z<=8.5,
 'front wheel and axle region': ((x-v.XF)**2+np.maximum(z-v.ZF,0)**2<=12.4**2),
 'rear wheel and axle region': ((x-v.XR)**2+np.maximum(z-v.ZR,0)**2<=17.4**2),
 'interior datum low cavity': (abs(y)<22)&(z<25)&(x>-89)&(x<86)}
for xx,yy in v.MOUNTS:regions['insert %s %s'%(xx,yy)]=((x-xx)**2+(y-yy)**2<=4.0**2)&(z<12.25)
for n,r in regions.items():
 q=diff&r;print(n, 'changed voxels',int(q.sum()),'approx mm3',round(q.sum()*v.H**3,3))
