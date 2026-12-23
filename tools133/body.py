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
from scipy.interpolate import RectBivariateSpline
src=Path('out/V132-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='11444f5a83cae844cc7745fe3ecefa9cc33cd7d08409a5ba5f80cba293407614'
# Longitudinal curves spanning the grille brow. Heights in shell coordinates.
F=RectBivariateSpline([18,23,27,32,38,45,52,60,66],[32,35,38,41,44,46,47,48],[
 [20,19.6,19,18,17,15,13,10],
 [21.4,21,20.7,20,19,17,15,12],
 [23.9,23.45,23.05,22.25,20.6,18.6,16,13],
 [26.95,26.52,26.05,25.2,23.35,20.6,18,15],
 [29.8,29.47,29.1,28.35,26.65,24.25,22.1,19],
 [32,31.65,31.37,30.82,29.6,28,26.25,23.3],
 [34.2,33.55,33,32.52,31.62,30.55,29,26.6],
 [36,35.6,35,34.22,33.52,32.72,31.8,30],
 [37,36.4,35.9,34.83,33.9,33.1,32.3,30.9]])
def surface(x,y):
 z=F.ev(x,y)
 # Rounded return toward the fixed inner wall.
 wall=CubicSpline([18,25,32,39,46,54,66],[26.8,28.6,30.8,32.35,35.1,37.8,41])(x)
 wall-= (y-33)*np.interp(x,[20,30,38,46,54],[4.6,4.3,3.1,1.8,1.5])
 return z+np.logaddexp(0,(wall-z)/1.05)*1.05
def weight(v):
 x,y,z=v.T
 y=abs(y)
 cap=np.interp(x,[17,28,36,43,49,56,63],[28,31,32.8,33.8,34.65,35.2,35.2])
 radius=np.hypot(x-66.875,z-11.4)
 return step((x-18)/7)*step((62-x)/10)*step((y-32.62)/1.05)*step((47.9-y)/2.55)*step((z-18.45)/2.2)*step((x-20)/3)*step((cap-z)/2)*step((radius-17.45)/2.9)
def shape(v):
 out=v.copy()
 w=weight(v)
 ids=np.flatnonzero(w>0)
 x,Y,z=v[ids].T
 y=abs(Y)
 edge=x-1.25*y+22.93
 band=step((edge-.35)/3)
 a=.25*step((39-x)/9)*band
 b=.32*band
 lo,hi=-5.,5.
 for _ in range(30):
  d=(lo+hi)/2
  below=z+d<surface(x-a*d,y+b*d)
  lo=np.where(below,d,lo)
  hi=np.where(below,hi,d)
 foot=1.25*y-22.93
 rise=surface(foot+.45,y)-21.3
 d=(d*band+(1-band)*rise)*w[ids]
 out[ids]+=np.c_[-a*d,np.sign(Y)*b*d,d]
 return out
def fair(m):
 from scipy.sparse import csr_matrix
 v=np.asarray(m.vertices)
 q=shape(v)
 ids=np.flatnonzero(weight(v)>0)
 e=m.edges
 e=e[np.isin(e[:,0],ids)]
 p,ix=np.unique(e,return_inverse=True)
 row,col=ix.reshape(-1,2).T
 A=csr_matrix((np.ones(len(row)),(row,col)),shape=(len(p),)*2)
 x,y,z=v[p].T
 w=weight(v[p])[:,None]
 edge=x-1.25*abs(y)+22.93
 rate=w*(.15+.45*step((9-edge[:,None])/6))
 h=q[p].copy()
 for _ in range(14):
  avg=A@h/np.maximum(1,A.sum(1).A)
  h+=rate*(avg-h)
 q[p]=h
 # Apply the same displacement on both sides.
 from scipy.spatial import cKDTree
 neg=ids[v[ids,1]<0]
 d,j=cKDTree(v).query(v[neg]*[1,-1,1])
 print('reflection',d.max())
 assert d.max()==0
 q[neg]=q[j]*[1,-1,1]
 return q
def refine(m,q):
 # Split only edges inside the profile mask. Stitch the transition on shared midpoints.
 w=weight(m.vertices.view(np.ndarray))
 w*=step((33.95-m.vertices[:,2])/1.1)
 f=m.faces.view(np.ndarray)
 pick=np.sum(w[f]>.08,axis=1)>=2
 local=f[pick]
 e=np.vstack([local[:,[k,(k+1)%3]] for k in range(3)])
 opp=local[:,[2,0,1]].T.flatten()
 cut=(w[e]>.08).all(1)
 e,opp=e[cut],opp[cut]
 keys,idx,cnt=np.unique(np.sort(e,axis=1),axis=0,return_inverse=True,return_counts=True)
 assert np.all(cnt==2)
 nb=opp[np.argsort(idx)].reshape(-1,2)
 mid=(q[keys].sum(1)*3+q[nb].sum(1))/8
 lookup={tuple(pair):i+len(q) for i,pair in enumerate(keys)}
 faces=[]
 for t0 in local:
  a,b,c=t0
  s=[lookup.get(tuple(sorted(p))) for p in [(a,b),(b,c),(c,a)]]
  if all(s):
   u,v,r=s
   faces.extend([(a,u,r),(b,v,u),(c,r,v),(u,v,r)])
  else:
   k=next(i for i,m0 in enumerate(s) if m0 is not None)
   a,b,c=np.roll(t0,-k)
   u=s[k]
   faces.extend([(a,u,c),(u,b,c)])
 # Loop vertex rule where all incident edges are inside the patch.
 from scipy.sparse import csr_matrix
 r,c=np.vstack([keys,keys[:,::-1]]).T
 A=csr_matrix((np.ones(len(r)),(r,c)),shape=(len(q),len(q)))
 n=A.sum(1).A.ravel()
 ids=np.flatnonzero((n==np.bincount(f.ravel(),minlength=len(q)))&(n>2))
 q[ids]=q[ids]*.625+(.375/n[ids,None])*(A@q)[ids]
 return t.Trimesh(np.vstack([q,mid]),np.vstack([f[~pick],faces]),process=False)
if __name__=='__main__':
 m=t.load(src)
 m=refine(m,fair(m))
 m.export('out/V133-shell.stl')
