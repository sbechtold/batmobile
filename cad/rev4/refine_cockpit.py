"""Machined-looking recessed cockpit glazing with printable frames and reinforced backing."""
from voxel_shell import *
original=np.load(W/'shell-refined.npz')['shell']
s=original.copy()
rec=next(t for t in json.loads((W/'components.json').read_text()) if t['name']=='Low wraparound sliding canopy')
sl,m=materialize(rec);c=np.zeros(SHAPE,bool);c[sl]=m
# Planar pane masks, softened at corners by 0.6mm morphological opening.
yy,zz=np.meshgrid(Y,Z)
u=(abs(yy)-1.45)/16.2
front=(u>=0)&(u<=1)&(zz>=35.9+0.95*u*u)&(zz<=42.7+.8*u-.5*u*u)
xx,zs=np.meshgrid(X,Z)
v=(zs-36.1)/7.6
side=(zs>=36.3)&(zs<=44.1-1.1*np.clip((xx-19)/8,0,1))&(xx>=-3.5+5.8*np.clip(v,0,1))&(xx<=27.6-3.4*np.clip(v,0,1))
st=ndi.generate_binary_structure(2,1)
front=ndi.binary_opening(front,structure=st,iterations=2)
side=ndi.binary_opening(side,structure=st,iterations=2)
# Full window pane recessed 0.7-1.3mm along the local projection axis, with beveled
# transitions and thicker backing so the detail does not make the cockpit fragile.
fd=ndi.distance_transform_edt(front,sampling=H)
sd=ndi.distance_transform_edt(side,sampling=H)
front_count=0;side_count=0
for k,j in np.argwhere(front):
 a=np.flatnonzero(c[k,j,:])
 if not len(a):continue
 q=a[0]
 # find original visible front skin, including original thin glazing, near canopy face.
 b=np.flatnonzero(original[k,j,max(0,q-4):q+5])
 if not len(b):continue
 start=max(0,q-4)+b[0]
 n=int(np.clip(round((.35+min(1.0,fd[k,j])*.95)/H),1,5))
 end=start+n
 # Keep 3.3 mm along the projection axis (roughly 2 mm normal on the sloped windshield).
 stop=min(end+12,a[-1]+1)
 s[k,j,start:end]=False;s[k,j,end:stop]=True
 front_count+=1
for k,i in np.argwhere(side):
 for sign in [-1,1]:
  a=np.flatnonzero(c[k,:,i]&(Y*sign>0))
  if not len(a):continue
  q=a[-1] if sign>0 else a[0]
  near=np.arange(max(0,q-4),min(len(Y),q+5))
  b=near[original[k,near,i]]
  if not len(b):continue
  start=b.max() if sign>0 else b.min()
  n=int(np.clip(round((.3+min(1.,sd[k,i])*.9)/H),1,4))
  end=start-sign*n
  # leave a 3mm thick solid patch along side projection axis.
  stop=end-sign*10
  # Don't cut over a front recess or within the roof intake.
  clear_idx=np.arange(start,end,-sign)
  if not original[k,clear_idx,i].all():continue
  s[k,clear_idx,i]=False
  backing=np.arange(end,stop,-sign)
  s[k,backing,i]=True
  side_count+=1
# Raise a slender integral window reveal outside each recess. This creates a legible
# paint edge, rather than relying on the shallow window panel itself.
for k,j in np.argwhere(ndi.binary_dilation(front,structure=st,iterations=3)&~front):
 a=np.flatnonzero(c[k,j,:])
 if not len(a):continue
 q=a[0]; b=np.flatnonzero(original[k,j,max(0,q-4):q+5])
 if not len(b):continue
 start=max(0,q-4)+b[0]
 s[k,j,start-2:start+2]=True
for k,i in np.argwhere(ndi.binary_dilation(side,structure=st,iterations=3)&~side):
 for sign in [-1,1]:
  a=np.flatnonzero(c[k,:,i]&(Y*sign>0))
  if not len(a):continue
  q=a[-1] if sign>0 else a[0]
  near=np.arange(max(0,q-4),min(len(Y),q+5))
  b=near[original[k,near,i]]
  if not len(b):continue
  start=b.max() if sign>0 else b.min()
  if not s[k,start,i]:continue
  s[k,start-1:start+2,i]=True
# The frame retains a central windshield divider and broad roof brow.
s,_,counts=largest(s)
print('front/side sections',front_count,side_count,'removed',round((original&~s).sum()*H**3,2),'added',round((s&~original).sum()*H**3,2))
np.savez_compressed(W/'shell-cockpit.npz',shell=s)
