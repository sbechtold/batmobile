from pathlib import Path
import sys,numpy as np
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent))
from check import raster,v,meshcheck,overlap
prior=P.parent/'simplified-shell-v15/batmobile-body-v15-simplified-interior-assembly.stl'
new=P/'batmobile-body-v16-smooth-rear-assembly.stl'
a=raster(prior);b=raster(new)
meshcheck(new)
x=v.X[None,:];y=v.Y[:,None]
for xx,yy in v.MOUNTS:
 disk=(x-xx)**2+(y-yy)**2<=1.9**2
 for zz in [7.25,8.15,9.05,10.25]:
  i=np.argmin(abs(v.Z-zz));aa=(~a[i]&disk).sum()*v.H**2;bb=(~b[i]&disk).sum()*v.H**2
  print('insert air section mm2',xx,yy,round(v.Z[i],2),round(aa,3),round(bb,3),flush=True)
for xx,zz,od,track,width in [(v.XF,v.ZF,20,64,12),(v.XR,v.ZR,30.25,78,16)]:
 env=((v.X[None,None,:]-xx)**2+(v.Z[:,None,None]-zz)**2<=(od/2)**2)&(abs(v.Y[None,:,None])>=track/2-width/2)&(abs(v.Y[None,:,None])<=track/2+width/2)
 print('wheel envelope overlap',xx,(a&env).sum()*v.H**3,(b&env).sum()*v.H**3,flush=True)
 assert not (b&env).any()
paths=[P.parent/'front-bore-v14/batmobile-front-drive-chassis-v14-front-bore-5p5-assembly.stl',P.parent/'cleanup-v10/front-drive-one-piece-cover-v8-flange-relief-assembly.stl',P.parent.parent/'rev5/out/front-drive-compound-gear-test-assembly.stl',P.parent/'bicone-v8/front-axle-bicone-gear-v8-tight-assembly.stl']
for path in paths:
 m=raster(path);overlap('V15 '+path.name,a,m);overlap('V16 '+path.name,b,m)
