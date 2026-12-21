from pathlib import Path
import sys,numpy as np
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent))
from check import raster,v,meshcheck,overlap
new=P/'batmobile-body-v21-cosmetic-refinement-assembly.stl'
b=raster(new)
meshcheck(new)
np.savez_compressed(P/"export-mask.npz",shell=b)
x=v.X[None,None,:];y=v.Y[None,:,None];z=v.Z[:,None,None]
for xx,yy in v.MOUNTS:
 disk=(x[0]-xx)**2+(y[0]-yy)**2<=1.9**2
 print('mount',xx,yy,'air section mm2',[(round(zz,2),round((~b[np.argmin(abs(v.Z-zz))]&disk).sum()*v.H**2,2)) for zz in [7.25,8.15,9.05,10.25]],flush=True)
for xx,zz,od,track,width in [(v.XF,v.ZF,20,64,12),(v.XR,v.ZR,30.25,78,16)]:
 # swept volume of round envelope for printed cross axle, diameter 4.66 mm plus tolerance.
 # 5.2 mm circular fit nominal radius also validated.
 slot=(x-xx)**2+np.maximum(z-zz,0)**2<=2.6**2
 tire=((x-xx)**2+np.maximum(z-zz,0)**2<=(od/2+.20)**2)&(abs(y)>=track/2-width/2-.2)&(abs(y)<=track/2+width/2+.2)
 print('swept axle volume overlap',xx,(b&slot).sum()*v.H**3,'swept tire volume overlap',(b&tire).sum()*v.H**3,flush=True)
 assert not (b&slot).any() and not (b&tire).any()
paths=[P.parent/'front-bore-v14/batmobile-front-drive-chassis-v14-front-bore-5p5-assembly.stl',P.parent/'cleanup-v10/front-drive-one-piece-cover-v8-flange-relief-assembly.stl',P.parent.parent/'rev5/out/front-drive-compound-gear-test-assembly.stl',P.parent/'bicone-v8/front-axle-bicone-gear-v8-tight-assembly.stl']
paths+=list((P.parent/'cleanup-v10').glob('motor-*-visual.stl'))
paths+=list((P.parent.parent/'rev6/out').glob('*strap-[01]-assembly.stl'))
for path in paths:
 m=raster(path);overlap('assembled '+path.name,b,m)
 sweep=np.maximum.accumulate(m[::-1],axis=0)[::-1]
 overlap('downward sweep '+path.name,b,sweep)
# Battery envelope used in V15 design, not a substitute for actual hardware check.
m=(x>=-5)&(x<=49)&(abs(y)<=13.5)&(z>=6.5)&(z<=24.5)
overlap('battery assembled',b,m);overlap('battery downward sweep',b,np.maximum.accumulate(m[::-1],axis=0)[::-1])
# Conservative switch body/flange envelope at its existing chassis datum.
sw=(abs(x-80)<=10.5)&(abs(y)<=3.5)&(z<=15.5)
overlap('switch 21x7 mm conservative downward sweep',b,sw)
assert not (b&sw).any()
