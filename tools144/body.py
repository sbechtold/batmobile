from pathlib import Path
import numpy as np,trimesh as t,manifold3d as md,hashlib
from scipy.interpolate import CubicSpline
M=md.Manifold
def solid(m):
 a=M(md.Mesh64(np.asarray(m.vertices),np.asarray(m.faces,dtype='uint64'),face_id=np.arange(len(m.faces),dtype="uint64")))
 assert a.status()==md.Error.NoError
 return a
def step(s):
 s=np.clip(s,0,1)
 return s**3*(10+s*(-15+6*s))
src=Path('out/V143-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='428da11d0b90c1fda487c21fbbbeba416153a2ab0b0cb6adfa635556ab7255ec'
from scipy.interpolate import BSpline
# A closed section from the inboard edge around the underside, up the
# outboard shoulder and over both lamps. Radii diminish into the rear dome.
def surround():
 controls=[
 # X, inboard, outboard, floor, crown, crown Y
 (97.23,31.22,45.27,.29,15.45,36),
 (98.1,30.86,46.18,.017,16.6,36),
 (100.5,30.91,46.23,.035,18,36.45),
 (102.6,31.05,45.75,.09,17.65,36.94),
 (104.9,31.5,44.98,.30,16.56,37.54),
 (106.5,32.48,44.04,.70,15.35,37.99),
 (107.38,34.35,42.67,1.72,13.65,38.13),
 (107.78,36.88,40.34,5.48,10.63,38.46),
 (107.78,38.47,38.47,8.32,8.32,38.47)]
 n=len(controls)
 b=BSpline(np.r_[[0]*3,np.linspace(0,1,n-2),[1]*3],controls,3)
 rings=[]
 N=96
 for x,l,r,h,u,cy in b(np.linspace(0,.976,52)):
  a=r-l;d=u-h
  p=np.array([[l,h+.49*d],[l,h+.20*d],[l+.06*a,h+.018*d],
   [l+.24*a,h],[l+.58*a,h],[l+.77*a,h+.026*d],
   [l+.90*a,h+.138*d],[r,h+.384*d],[r,h+.62*d],
   [r-.048*a,h+.84*d],[cy+.25*a,u],[cy,u+.01*d],
   [cy-.24*a,u],[l,h+.862*d]])
  m=len(p)
  yz=BSpline(np.arange(m+7)-3,np.vstack([p,p[:3]]),3)(np.arange(N)*m/N)
  rings.append(np.c_[np.full(N,x),yz])
 f=[]
 for j in range(len(rings)-1):
  for i in range(N):
   a=j*N+i;b=j*N+(i+1)%N
   f.extend([[a,b,b+N],[a,b+N,a+N]])
 k=(len(rings)-1)*N
 for i in range(N):
  j=(i+1)%N
  f.extend([[k+N,j,i],[k+N+1,i+k,j+k]])
 p=t.Trimesh(np.vstack([*rings,[97.23,38,8],[107.78,38.47,8.32]]),f,process=False)
 if p.volume<0:p.invert()
 assert p.is_volume
 return solid(p)
if __name__=='__main__':
 m=t.load(src)
 g=(solid(m)+surround()).to_mesh64()
 from scipy.sparse import coo_matrix
 v=g.vert_properties[:,:3].copy()
 f=g.tri_verts.copy()
 x,y,z=v.T.copy()
 w=step((x-97.34)/1.4)*step((105.4-x)/1.3)*step((y-30.82)/1.8)*step((z-.03)/1.3)*step((18.5-z)/2)
 # Relax the join into the original skin. Pin the cylindrical barrels.
 w*=np.where(x>104.7,step((np.minimum(np.hypot(y-39.15,z-4.56)-3.16,np.hypot(y-39.15,z-12.33)-3.91))/.7),1)
 I=np.flatnonzero(w>0)
 a=f.flatten();b=np.roll(f,1,axis=1).flatten()
 adj=coo_matrix((np.ones(len(a)),(a,b)),shape=(len(v),len(v))).tocsr()[I]
 avg=adj.multiply(1/adj.sum(1).A).tocsr()
 for _ in range(42):
  v[I]+=.52*w[I,None]*(avg@v-v[I])
 # Merge very short splits of the cylinder/skin seam before float32 export.
 from scipy.sparse.csgraph import connected_components
 a=f.ravel();b=np.roll(f,1,axis=1).ravel()
 sel=(x[a]>104.75)&(x[b]>104.75)&(x[a]<107.8)&(x[b]<107.8)&(y[a]>31)&(z[a]<17)&(z[b]<17)
 a,b=a[sel],b[sel]
 short=np.linalg.norm(v[a]-v[b],axis=1)<.00001
 count,group=connected_components(coo_matrix((np.ones(short.sum()),(a[short],b[short])),shape=(len(v),len(v))),directed=False)
 v=np.column_stack([np.bincount(group,t)/np.bincount(group) for t in v.T])
 f=group[f]
 f=f[np.all(f!=np.roll(f,1,axis=1),axis=1)]
 # Ease triangulation at the barrel roots, with both rims pinned.
 x,y,z=v.T
 a=f.ravel();b=np.roll(f,1,axis=1).ravel()
 sel=(x[a]>104.75)&(x[b]>104.65)&(x[a]<107.81)&(x[b]<107.81)&(y[a]>31)&(z[a]<17)&(z[b]<17)
 a,b=a[sel],b[sel]
 I=np.unique(a)
 adj=coo_matrix((np.ones(len(a)),(a,b)),shape=(len(v),len(v))).tocsr()[I]
 avg=adj.multiply(1/adj.sum(1).A).tocsr()
 v[I]+=.28*(avg@v-v[I])
 t.Trimesh(v,f,process=False).export('out/V144-shell.stl')
