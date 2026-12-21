"""Back off detail only where a coarse facet would fold across its neighbor."""
import bpy,numpy as np
from mathutils.bvhtree import BVHTree
from scipy.spatial import cKDTree
data=np.load('build/m89/patch.npz')
p,f,sel,delta=[data[k] for k in ('p','f','sel','delta')]
f=f[np.any(sel[f],axis=1)].astype('i')
w=np.ones(len(delta))
for i in range(8):
 v=p.copy()
 v[sel]+=w[:,None]*delta
 tree=BVHTree.FromPolygons(v,f,all_triangles=True)
 hits=[(a,b) for a,b in tree.overlap(tree) if a<b and set(f[a]).isdisjoint(f[b])]
 print('local overlaps',len(hits),flush=True)
 if not hits:break
 d=cKDTree(p[np.unique(f[np.array(hits)])]).query(p[sel])[0]
 t=np.clip((d-.18)/1.18,0,1)
 w*=.22+.78*t*t*(3-2*t)
assert not hits
print('detail vertices adjusted',np.sum(w<.999),len(w))
np.save('build/m89/vertices.npy',v)
