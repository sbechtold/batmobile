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
def contour(m):
 # Shared coordinates for both sides. Keep the rising fin web and trunk locked.
 x,y,z=m.vertices.T.copy()
 y=abs(y)
 ceiling=np.interp(x,[32,46,57,69,77,83,90],[28,32,34.9,35.7,33.6,30.4,27])
 idx=np.flatnonzero((x>32)&(x<90)&(z>18)&(z<ceiling)&(y>34.5))
 a,b,h=x[idx],y[idx],z[idx]
 # Lift the low point at the front of the flare. Keep the grille and wheel lip untouched.
 blend=step((b-34.5)/5)*step((ceiling[idx]-h)/2.6)*step((h-18)/4.6)*step((a-32)/6)*step((90-a)/5)
 outer=step((np.hypot(a-66.875,h-10.125)-20.2)/2.7)
 dz=CubicSpline([32,36,39,43,48,53,60,67,73,78,83,87,90],[0,.66,1.45,1.12,.66,.55,.31,0,-.16,-.38,-.42,-.2,0],bc_type='clamped')(a)
 fillet=.76*np.exp(-((a-44)/6.8)**2-((b-h-20)/5.1)**2)*blend*outer
 m.vertices[idx,1]-=np.sign(m.vertices[idx,1])*fillet
 m.vertices[idx,2]+=dz*blend*outer-fillet
def arch(stations,base):
 # Stations are (lateral coordinate, horizontal radius, vertical radius).
 n=144
 ang=np.linspace(0,np.pi,n+1)
 layers=[]
 for y,r,h in stations:
  xx=np.r_[r,r*np.cos(ang),-r]
  zz=np.r_[base,11.4+h*np.sin(ang),base]
  layers.append(np.c_[xx+66.875,np.full(len(xx),y),zz])
 k=len(xx);f=[]
 for j in range(len(layers)-1):
  for i in range(k):
   a=j*k+i;b=j*k+(i+1)%k
   f.extend([(a,b,b+k),(a,b+k,a+k)])
 last=k*(len(layers)-1)
 for i in range(1,k-1):f.extend([(0,i+1,i),(last,last+i,last+i+1)])
 p=t.Trimesh(np.vstack(layers),f)
 if p.volume<0:p.invert()
 assert p.is_volume
 return solid(p)
def both(m):return m+m.mirror((0,1,0))
def build():
 src=Path('out/V130-shell.stl')
 assert hashlib.sha256(src.read_bytes()).hexdigest()=='7a690ea878a42d884d7d0fc6d8e39429b882ac3040d916dc2e7588a3b8559ce2'
 m=t.load(src)
 contour(m)
 fill=arch([(30.14,18.97,20.65),(38,19.18,20.4),(42,19.2,19.1),(45.912,18.27,17.95)],.042)
 cutter=arch([(30.13,16.58,16.8),(44.35,16.58,16.8),(45.45,16.66,16.88),(46.2,16.91,17.13),(47.1,17.5,17.72),(48.6,18.92,19.14),(53,23.32,23.54)],-2)
 o=(solid(m)+both(fill))-both(cutter)
 print(o.status(),o.num_tri(),flush=True)
 g=o.to_mesh64()
 dest=Path('out/V131-shell.stl')
 t.Trimesh(g.vert_properties[:,:3],g.tri_verts,process=False).export(dest)
 n=t.load(dest)
 print(n.is_volume,n.body_count,len(n.faces),n.area_faces.min(),n.bounds,flush=True)
 print(hashlib.sha256(dest.read_bytes()).hexdigest())
if __name__=='__main__':build()
