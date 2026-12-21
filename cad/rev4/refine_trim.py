"""Low-profile conformal fender strakes and shortened turbine spinner.
Uses original cleared shell; only modifies selected detail neighborhoods."""
from voxel_shell import *
s=np.load(W/'shell-cleared.npz')['shell'].copy()
core=np.load(W/'outer.npz')['core']
original=s.copy()
records=json.loads((W/'components.json').read_text())
details=[r for r in records if any(n in r['name'] for n in ('Stacked side gill lips','Exposed lower side pipe'))]
# Remove the original protruding trim and its small bridging material; keep the fender skin.
for r in details:
 side=1 if r['bounds'][0][1]>0 else -1
 b=np.array(r['bounds'])
 for gz in np.flatnonzero((Z>=b[0,2]-.9)&(Z<=b[1,2]+.9)):
  for gx in np.flatnonzero((X>=b[0,0]-.9)&(X<=b[1,0]+.9)):
   body=np.flatnonzero(core[gz,:,gx]&(Y*side>0))
   if len(body):
    wall=body.max() if side>0 else body.min()
    s[gz,:,gx]&=~((Y*side>Y[wall]*side)&(Y*side>23))
# Add soft ridges conforming to the fender surface. No floating or projecting slabs.
for r in details:
 sl,d=materialize(r); side=1 if r['bounds'][0][1]>0 else -1
 gill='gill' in r['name']
 b=np.array(r['bounds'])
 xmid=(b[0,0]+b[1,0])/2; half=(b[1,0]-b[0,0])/2
 for xi in range(d.shape[2]):
  idx=np.argwhere(d[:,:,xi])
  if not len(idx):continue
  gx=xi+sl[2].start
  # tapered ends, curved rib height; raise the bottom gill 0.8mm from rocker
  height=0.95 if gill else 0.77
  edge=min(1.,max(0.,(half-abs(X[gx]-xmid))/1.25))
  zc=float(Z[sl[0].start]+H*np.mean(idx[:,0]))
  if gill and b[0,2]<9:zc+=.8
  rz=1.03 if gill else .75
  for gz in np.flatnonzero(abs(Z-zc)<=rz):
   protrusion=height*edge*np.sqrt(max(0,1-((Z[gz]-zc)/rz)**2))
   n=int(round(protrusion/H))
   if n<1:continue
   body=np.flatnonzero(core[gz,:,gx]&(Y*side>0))
   if not len(body):continue
   wall=body.max() if side>0 else body.min()
   lo,hi=sorted([wall-side*2,wall+side*n])
   s[gz,lo:hi+1,gx]=True
# Shorten spinner by 40% from fixed rear anchor, preserving its rounded profile.
anchor=-89.0; ratio=.60
rr=Y[None,:]**2+(Z[:,None]-22.1)**2
old_spinner=original.copy()
for gx in np.flatnonzero(X< -91.95):
 s[:,:,gx]&=~(rr<4.15**2)
 oldx=anchor+(X[gx]-anchor)/ratio
 if oldx<X[0] or oldx<-113:continue
 ix=int(np.argmin(abs(X-oldx)))
 s[:,:,gx]|=old_spinner[:,:,ix]&(rr<4.15**2)
# preserve the rotor and rear attachment untouched at x>=-91.95
s,_,c=largest(s)
print('removed',round((original&~s).sum()*H**3,2),'added',round((s&~original).sum()*H**3,2),'mm3')
np.savez_compressed(W/'shell-refined.npz',shell=s)
