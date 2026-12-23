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
def corner():
 rings=[]
 for z in np.r_[.062,.094,.15,.23,.35,.51,.71,.95,1.22,1.54,1.89,2.26,np.linspace(2.6,11.2,47)]:
  bottom=1-np.sqrt(1-max(0,1-(z-.062)/2.56)**2)
  roll=step((z-6.2)/4.4)
  left=31.014+1.34*bottom
  inset=.79*step((z-7.2)/2.3)
  rear=104.745-3.98*bottom-1.65*roll
  rad=1.83-.96*bottom+.48*roll
  u=np.linspace(0,np.pi/2,16)
  xy=[(97.32,left+2.28*step((2.84-z)/2.84))]+[(x,left-inset*step((x-97.69)/2.05)+2.28*step((2.84-z)/2.84)*step((99-x)/1.68)) for x in np.linspace(97.44,rear-rad,21)[:-1]]
  xy+=list(zip(rear-rad+rad*np.sin(u),left-inset+rad*(1-np.cos(u))))
  xy+=[(x,y) for y,x in zip(np.linspace(left-inset+rad,35.82,15)[1:],rear-.44*step(np.linspace(0,1,15)[1:]))]+[(97.32,35.82)]
  rings.append(np.c_[xy,np.full(len(xy),z)])
 n=len(xy);f=[]
 for k in range(len(rings)-1):
  for i in range(n):
   a=k*n+i;b=k*n+(i+1)%n
   f.extend([[a,b,b+n],[a,b+n,a+n]])
 k=(len(rings)-1)*n
 f.extend(md.triangulate([rings[0][:,:2]],allow_convex=False)[:,::-1]);f.extend(k+md.triangulate([rings[-1][:,:2]],allow_convex=False))
 p=t.Trimesh(np.vstack(rings),f,process=False)
 assert p.is_volume
 return solid(p)
if __name__=='__main__':
 m=t.load(src)
 g=(solid(m)+corner()).to_mesh64()
 from scipy.sparse import coo_matrix
 v=g.vert_properties[:,:3].copy()
 f=g.tri_verts.copy()
 x,y,z=v.T.copy()
 w=step((x-97.34)/1.4)*step((y-30.48)/1.34)*step((z-.15)/1.65)*step((18.42-z)/2)
 w*=1-step((y-34.1)/1.35)*step((x-102.95)/1.28)*step((43.95-y)/1.21)
 w*=step((104.79-x)/.34)+step((x-104.45)/.34)*step((35.5-y)/1.6)
 w*=step((np.hypot(y-39.15,z-12.33)-3.94)/1.05)*step((np.hypot(y-39.15,z-4.56)-3.24)/1.05)
 I=np.flatnonzero(w>0)
 a=f.flatten();b=np.roll(f,1,axis=1).flatten()
 adj=coo_matrix((np.ones(len(a)),(a,b)),shape=(len(v),len(v))).tocsr()[I]
 w[I[np.asarray(adj@((y<29.98)|(x<97.27)).astype(float)).ravel()>0]]=0
 avg=adj.multiply(1/adj.sum(1).A).tocsr()
 for _ in range(26):
  v[I]+=.52*w[I,None]*(avg@v-v[I])
 t.Trimesh(v,f,process=False).export('out/V145-shell.stl')
