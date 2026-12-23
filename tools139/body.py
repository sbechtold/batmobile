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
src=Path('out/V138-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='123564f1f2b1df83e84d251065be39090d01af38a238844a7fac71c08c98ee0f'
xs=[33,36,40,45,50,55,60,65,70,75,80,85,90,95]
width=CubicSpline(xs,[47.12,47.21,47.36,47.58,47.82,48.06,48.25,48.33,48.31,48.18,47.94,47.58,47.19,46.65])
peak=CubicSpline(xs,[9,10,11.8,14.4,17.6,21,24,25.65,25.3,22.8,18.9,14.6,11.8,10])
def skin(x,z):
 h=z-peak(x)
 k=step((x-72)/14)
 return width(x)-(.00155+.00135*k)*h*h-(.0011+.0049*step((x-39)/12)+.002*k)*np.maximum(h,0)**2-(.28+.12*k)*np.exp(-z/1.24)-.6*np.exp(-z/.27)
def panel(m):
 x,y,z=np.array(m.vertices).T
 r=np.hypot(x-66.875,np.maximum(z-11.4,0)*16.58/16.8)
 height=np.interp(x,[34,37,42,48,55,66,75,82,90],[20,22,26.5,30.2,33.3,34.3,32,27.4,21])
 w=step((x-33.78)/1.95)*step((92-x)/5.6)*step((height-z)/2.8)*step((y-44.6)/1.86)*step((z-.04)/1.2)
 ids=np.flatnonzero(w>0)
 a,b,c=x[ids],y[ids],z[ids]
 # Round the vertical change in direction where the angled vent face ends.
 t=skin(a,c)
 face=.8*(a+22.93)-.09*step((a-33.7)/2.5)
 t-=np.maximum(t-face,0)+np.maximum(.48-abs(t-face),0)**2/1.92
 # Leave room for the continuous arch return
 t-=.45*step((19.3-r[ids])/1.35)
 m.vertices[ids,1]+=w[ids]*(t-b)
 return m
def arch():
 angle=np.linspace(0,np.pi,145)
 zs=np.r_[.036,.13,.24,.39,.62,.91,1.3,1.8,2.5,3.4,4.6,6,8,10]
 layers=[]
 for r,dy in [(16.565,None),(16.565,-.23),(16.585,-.124),(16.634,-.058),(16.71,-.014),(16.8,0),(17.15,0),(17.6,0),(18.1,0),(18.6,0),(18.93,0),(19.4,None)]:
  x=66.875+r*np.r_[np.ones(len(zs)),np.cos(angle),-np.ones(len(zs))]
  z=np.r_[zs,11.412+(r+.22)*np.sin(angle),zs[::-1]]
  y=skin(x,z)+dy if dy!=None else np.full(len(x),45.69)
  layers.append(np.c_[x,y,z])
 n=len(x);f=[]
 for j in range(len(layers)):
  for i in range(n-1):
   a=j*n+i;b=((j+1)%len(layers))*n+i
   f.extend([[a,a+1,b],[b,a+1,b+1]])
 # End sections at print base
 for j in range(1,len(layers)-1):
  a=j*n;b=a+n
  f.extend([[0,a,b],[n-1,b+n-1,a+n-1]])
 p=t.Trimesh(np.vstack(layers),f,process=False)
 if p.volume<0:p.invert()
 assert p.is_volume
 return solid(p)
if __name__=='__main__':
 m=panel(t.load(src))
 g=(solid(m)+arch()).to_mesh64()
 v=np.array(g.vert_properties[:,:3])
 x,y,z=v.T
 r=np.hypot(x-66.875,np.maximum(0,z-11.4)*16.58/16.8)
 d=skin(x,z)-y
 w=step((r-17.3)/.5)*step((21.9-r)/2.65)*step((.96-abs(d))/.54)*step((y-44.8)/.66)
 v[:,1]+=d*w*.978*step((z-.26)/.91)
 # Relax the upper blend only, keeping the arch edge and the main fold fixed.
 from scipy.sparse import csr_matrix
 h=np.interp(x,[34,37,42,48,55,66,75,82,90],[20,22,26.5,30.2,33.3,34.3,32,27.4,21])
 w=step((x-35)/4)*step((86-x)/5)*step((y-44.65)/1.4)*step((z-h+5)/2.7)*step((h-z)/1.3)*step((r-17.3)/1.2)
 a,b,c=g.tri_verts.T
 i,j=np.r_[a,b,c],np.r_[b,c,a]
 A=csr_matrix((np.ones(len(i)),(i,j)),shape=(len(v),)*2)
 ids=np.flatnonzero(w>0)
 A=A[ids]
 n=A.sum(1).A
 for _ in range(6):
  v[ids]+=.44*w[ids,None]*(A@v/n-v[ids])
 t.Trimesh(v,g.tri_verts,process=False).export("out/V139-shell.stl")
