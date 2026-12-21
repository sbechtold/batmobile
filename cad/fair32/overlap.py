"""Broad phase in Blender, double precision separating axes for candidate triangles."""
import sys,numpy as np
from mathutils.bvhtree import BVHTree
a=np.memmap(sys.argv[-1],dtype=[('n','f4',3),('v','f4',(3,3)),('tag','u2')],mode='r',offset=84)['v']
v=np.load('build/m32/vertices.npy');f=np.load('build/m32/index.npy');assert len(f)==len(a)
def touching(t,u):
 e=np.roll(t,1,0)-t;f=np.roll(u,1,0)-u
 n=np.cross(e[0],e[1]);m=np.cross(f[0],f[1])
 ax=np.vstack([n,m,np.cross(e[:,None],f).reshape(-1,3),np.cross(n,e),np.cross(m,f)])
 r=(t-t[0])@ax.T;s=(u-t[0])@ax.T
 return not ((r.max(0)<s.min(0))|(s.max(0)<r.min(0))).any()
issues=[]
for k in [0]:
 b=BVHTree.FromPolygons(v.tolist(),f.tolist(),all_triangles=True)
 bad=[(i,j) for i,j in b.overlap(b) if i<j and not set(f[i]).intersection(f[j]) and touching(v[f[i]].astype(float),v[f[j]].astype(float))]
 print(k,len(bad),'nonadjacent triangle contacts',flush=True)
 if bad:issues.extend(v[f[np.asarray(bad)]])
np.save('build/m32/contacts.npy',np.asarray(issues))
assert not issues
