from records import records,pts
import numpy as np
from scipy.spatial import cKDTree
p=pts(records('out/V150-shell.stl')[975750:]).reshape(-1,3)
for side in (1,-1):
 xy=p[p[:,1]*side>0,:2]*[1,side]
 tree=cKDTree(xy)
 widths=[]
 limits=[]
 for t in np.linspace(0,1,16):
  y=1.96+19.08*t
  rear=-16.57+.006*y*y+4.3*(y/21)**6+.012
  front=rear-(3.664+1.17*(y/21)**2)
  k=1.628+.718375/2+t*15*1.268375
  m=(rear+front)/2
  error,ids=tree.query([[m,k-.718375/2],[m,k+.718375/2],[front,k],[rear,k]])
  assert error.max()<.000005
  limits.append(xy[ids[:2],1])
 limits=np.array(limits)
 gaps=limits[1:,0]-limits[:-1,1]
 print('side',side,'slots',len(limits),'outer Y limits',limits[0,0],limits[-1,1],'divider range',gaps.min(),gaps.max())
 assert np.max(abs(gaps-.55))<.000005
