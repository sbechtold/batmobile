"""Height study in bed coordinates. Keep the original triangle ordering."""
import numpy as np
from pathlib import Path
old=Path('build/m91/Batmobile-V91-exterior-proof.stl')
new=Path('build/m93/Batmobile-V93-height-study.stl')
dtype=np.dtype('3f4,(3,3)f4,u2')
def ramp(q):
 t=np.clip(q,0,1)
 return t*t*(3-2*t)
data=np.fromfile(old,dtype,offset=84)
p=data['f1'].reshape(-1,3).astype(float)
x,y,z=p.T
# The full arch guard extends through the axle relief and well back wall.
lift=ramp((z-11)/18)
for cx,cz,rad,width in [(-72.12,10,16,4.8),(66.88,12.125,17.5,5.6)]:
 d=np.hypot(x-cx,np.maximum(0,z-cz))
 lift*=1-(1-ramp((d-rad)/width))*np.maximum(ramp((abs(y)-17)/7),1-ramp((z-17)/6))
# Blend away the height gain at the nose and below the rear fin roots.
lift*=1-ramp((x-80)/11)*(1-ramp((z-23)/15))
q=data['f1']
# Translate the central intake as a unit above its lower skirt.
core=(1-ramp((x+82)/5))*(1-ramp((abs(y)-15)/8))
dz=.19*z*lift*(1-core)+5.83*ramp(z/4.6)*core
q[:,:,2]=(z+dz).reshape(-1,3)
a,b,c=q.transpose(1,0,2).astype(float)
n=np.cross(b-a,c-a)
data['f0']=n/np.linalg.norm(n,axis=1)[:,None]
with new.open('wb') as out:
 with old.open('rb') as src:out.write(src.read(84))
 data.tofile(out)
u=np.fromfile(new,dtype,offset=84)['f1'].reshape(-1,3)
assert np.array_equal(u[:,:2],p[:,:2])
for name,mask in [("front",(np.hypot(x+72.12,np.maximum(0,z-10))<=16)&((abs(y)>=24)|((z<=17)&(abs(x+72.12)<4.3)))),("rear",(np.hypot(x-66.88,np.maximum(0,z-12.125))<=17.5)&((abs(y)>=24)|(z<=17))),("base",z==0)]:
 assert np.array_equal(p[mask],u[mask])
 print(name,'fixed triangle corners',mask.sum())
for title,mask in [('cockpit',(x>0)&(x<48)&(abs(y)<17)),('overall',x<120)]:
 print(title,'height from road',z[mask].max()+3,u[mask,2].max()+3)
