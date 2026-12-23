import numpy as np,trimesh as t,shapely as sh,hashlib
from pathlib import Path
src=Path('out/V146-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='826a3718999612cb0c2fda3b75f53e65e625d942f125b23f8083ae0a335766cc'
def boundary(m):
 v=np.array(m.vertices);f=np.array(m.faces)
 x,y,z=v.T;y=abs(y)
 floor=np.minimum(np.interp(x,[-23,-12,0,8,30,40],[25.7,26,34.3,37.7,40.1,39.2]),np.interp(x,[-23,-10,0,12,30,40],[25.7,26,34.3,38.6,41.1,40.2])-np.maximum(0,y-13)*1.035)
 floor=np.maximum(floor,np.interp(x,[-22,-10,0,15,28,40],[25,25,26,28,30,30]))
 keep=(x>-21.94)&(x<41.75)&(y<23.55)&(z>floor)
 keep=keep[f].any(1)
 # Keep only the upper skin.
 import scipy.sparse as sp
 a,b=m.face_adjacency.T
 ids=keep[a]&keep[b]
 _,l=sp.csgraph.connected_components(sp.coo_matrix((np.ones(ids.sum()),(a[ids],b[ids])),shape=(len(f),)*2),directed=False)
 mask=l==np.bincount(l).argmax()
 for _ in range(20):
  a,b=m.face_adjacency.T
  edges=m.face_adjacency_edges[mask[a]!=mask[b]]
  bad=np.where(np.bincount(edges.ravel())>2)[0]
  if not len(bad):break
  mask |= np.isin(f,bad).any(1)
 e=f[mask][:,[[0,1],[1,2],[2,0]]].reshape(-1,2)
 _,idx,c=np.unique(np.sort(e,axis=1),axis=0,return_index=True,return_counts=True)
 e=e[idx[c==1]]
 d=dict(e);loops=[]
 while d:
  loop=[next(iter(d))]
  while loop[-1] in d:loop.append(d.pop(loop[-1]))
  loops.append(np.array(loop[:-1]))
 print('edges',len(e),'loops',len(loops),'masked',mask.sum())
 for loop in sorted(loops,key=len,reverse=True)[:8]:
  q=v[loop];print(len(q),q.min(0),q.max(0),sh.is_valid_reason(sh.Polygon(q[:,:2])) if len(q)>2 else '-')
 return mask,max(loops,key=len)
