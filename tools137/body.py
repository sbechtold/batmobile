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
src=Path('out/V133-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='d6fc227301132863c65887514187542d7c58cee45ebba7477439b65cac63e305'
# Use the same uncreased V133 surface that was used to generate V134.
arc=CubicSpline([26,32,36,43,50,58,65,71,77,82,87,92,98],
 [21,19.6,20.1,16.9,14.6,12.5,11.9,12.25,13.5,16.4,20.2,24.5,29.5])
def weight(v):
 x,Y,z=v.T
 y=abs(Y)
 r=np.hypot(x-66.875,np.maximum(z-11.4,0))
 cap=np.interp(x,[70,80,85,93,100],[34,31,28,23,20])
 return step((x-72)/7)*step((103-x)/4)*step((y-43.05)/1.9)*step((cap-z)/3)*step((r-17.35)/2.55)*step((z-.6)/3)
def fair(m):
 from scipy.sparse import csr_matrix
 q=np.array(m.vertices)
 w=weight(q)
 e=m.edges
 e=e[w[e[:,0]]>0]
 p,ix=np.unique(e,return_inverse=True)
 row,col=ix.reshape(-1,2).T
 A=csr_matrix((np.ones(len(row)),(row,col)),shape=(len(p),)*2)
 h=q[p].copy()
 n=np.maximum(1,A.sum(1).A)
 for _ in range(12):
  h+=.48*w[p,None]*(A@h/n-h)
 q[p]=h
 return q
def field(v,k=0):
 x,Y,z=v.T
 y=abs(Y)
 r=np.hypot(x-66.875,np.maximum(z-11.4,0))
 # Rounded turn from the vertical edge of the grille to the crown.
 side=x-36.65-.055*(z-8)+1.35*step((z-9)/13)
 top=y-z-arc(x)-3.35*step((56-x)/23)
 d=np.minimum(side,top)-np.maximum(1.65-np.abs(side-top),0)**2/6.6
 cap=np.interp(x,[70,80,85,93,100],[36,33,30,24,19])
 taper=step((x-33.65)/2.75)*step((100-x)/9)*step((y-42)/2.4)*step((z-.12)/2)*step((r-17.6)/2.25)*step((cap-z)/2.4)
 return d,taper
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
def insert(v,f,k):
 # Split intersected triangles on the line of the fold and keep original boundary faces.
 d,a=field(v,k)
 cut=(d[f].min(1)<0)&(d[f].max(1)>0)&(a[f].max(1)>0)
 ff=f[cut]
 e=np.vstack([ff[:,[i,(i+1)%3]] for i in range(3)])
 e=np.unique(np.sort(e,axis=1),axis=0)
 i,j=e.T
 e=e[(d[i]*d[j]<0)&(np.maximum(a[i],a[j])>.001)]
 i,j=e.T
 t0=d[i]/(d[i]-d[j])
 keep=(t0>.022)&(t0<.978)
 e=e[keep]
 i,j=e.T
 new=v[i]+(v[j]-v[i])*t0[keep,None]
 lookup={tuple(pair):n+len(v) for n,pair in enumerate(e)}
 near=np.isin(f,e.ravel()).sum(1)>=2
 faces=[]
 for tri in f[near]:
  a,b,c=tri
  s=[lookup.get(tuple(sorted(pair))) for pair in [(a,b),(b,c),(c,a)]]
  n=sum(m is not None for m in s)
  if n==0:faces.append(tri)
  elif n==1:
   h=next(i for i,u in enumerate(s) if u is not None)
   a,b,c=np.roll(tri,-h)
   faces.extend([(a,s[h],c),(s[h],b,c)])
  else:
   assert n==2
   h=(s.index(None)+1)%3
   a,b,c=np.roll(tri,-h)
   u,r=s[h],s[(h+1)%3]
   faces.extend([(a,u,r),(u,b,r),(r,c,a)])
 return np.vstack([v,new]),np.vstack([f[~near],faces])
def form(v):
 out=v.copy()
 d,w=field(v)
 x,Y,z=v.T
 rise=step((z-17)/10)*step((x-35)/7)
 length=np.where(d<0,3.4+rise*1.6,5.7)
 s=np.maximum(0,1-abs(d)/length)
 h=w*s**2*(.59-.12*step((x-76)/15))
 out[:,1]+=np.sign(Y)*h
 out[:,2]+=h*rise
 # Solve for the rounded intersection of the vent face and a continuous
 # rising crown. Project diagonally, preserving the vertical vent wall.
 X,Y,Z=out.T
 y=abs(Y)
 mask=step((y-35)/2.7)*step((47.1-y)/1.45)*step((Z-18.15)/1.85)*step((31-Z)/3)*step((X-21)/3)*step((46-X)/7)
 ids=np.flatnonzero(mask>0)
 x,y,z=X[ids],y[ids],Z[ids]
 face=1.25*y-22.93+.72*step((y-42.3)/4.0)
 height=20.12+.245*(y-37)-.014*(y-38)**2
 slope=.823+.011*(y-37)
 roll=.175
 low,high=-4,4
 for _ in range(32):
  dz=(low+high)*.5
  p=x-face-.65*dz
  top=height+slope*p-.017*p*p
  inside=np.logaddexp(-p/roll,(z+dz-top)/roll)<0
  low=np.where(inside,dz,low)
  high=np.where(inside,high,dz)
 dz*=mask[ids]*step((4-abs(dz))/1.6)
 out[ids,0]-=.65*dz
 out[ids,2]+=dz
 return out
if __name__=='__main__':
 m=t.load(src)
 g=refine(m,fair(m))
 v,f=insert(np.asarray(g.vertices),np.asarray(g.faces),0)
 t.Trimesh(form(v),f,process=False).export('out/V137-shell.stl')
