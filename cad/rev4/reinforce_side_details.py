"""Fuse side gill lips and side pipes to the body using concealed radial backing."""
from voxel_shell import *
s=np.load(W/'shell-cleared.npz')['shell'].copy()
core=np.load(W/'outer.npz')['core']
original=s.copy()
records=json.loads((W/'components.json').read_text())
for r in records:
 if not any(n in r['name'] for n in ('Stacked side gill lips','Exposed lower side pipe')):continue
 sl,d=materialize(r); side=1 if r['bounds'][0][1]>0 else -1
 added=0
 for zi,xi in np.argwhere(d.any(axis=1)):
  gz=zi+sl[0].start;gx=xi+sl[2].start
  detail_y=np.flatnonzero(d[zi,:,xi])+sl[1].start
  body_y=np.flatnonzero(core[gz,:,gx]&(Y*side>0))
  if not len(body_y):continue
  # Fill behind every cross section of the existing trim. Stop short of exposed outer face.
  out=detail_y.max() if side>0 else detail_y.min()
  wall=body_y.max() if side>0 else body_y.min()
  if side*(out-wall)<=0:continue
  # overlap body by 0.9 mm in its existing skin; overlap the curved trim fully.
  start=wall-side*3
  lo,hi=sorted([start,out])
  added+=np.count_nonzero(~s[gz,lo:hi+1,gx])
  s[gz,lo:hi+1,gx]=True
 print(r['name'], 'added voxels',added)
s=ndi.binary_fill_holes(s);s,_,c=largest(s)
print('total material added',round((s&~original).sum()*H**3,2),'mm3')
np.savez_compressed(W/'shell-reinforced.npz',shell=s)
