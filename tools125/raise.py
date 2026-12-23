import numpy as np,trimesh as t,vtk,hashlib
from scipy.interpolate import RectBivariateSpline,CubicSpline
from scipy.ndimage import gaussian_filter
from pathlib import Path
src=Path('out/V116-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='b0894238fc0c24362be9294d2eb20ad1499af21378c0b0fc90310b9493039226'
r=vtk.vtkSTLReader();r.SetFileName(str(src));r.Update()
a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
# Sample crown. Bridge only the old louver mouths using the intervening lands.
u=np.arange(41,96,.2)+.003
v=np.arange(0,22,.2)+.002
def height(x,y):
 p=[0.]*3
 assert a.IntersectWithLine([x,y,60],[x,y,0],1e-8,vtk.mutable(0.),p,[0.]*3,vtk.mutable(0),vtk.mutable(0))
 return p[2]
def row(y):
 z=np.array([height(x,y) for x in u])
 ok=np.ones(len(u),bool)
 for i in range(6):
  end=15.15-.54*i
  if 2.25<y<end+.1:
   ok &= abs(u-(70.45+2.27*i+.54*((y-2.34)/(end-2.34))**2))>.78
 return CubicSpline(u[ok],z[ok])(u)
h=RectBivariateSpline(u,v,gaussian_filter(np.array([row(y) for y in v]).T,2))
m=t.load(src)
x,y,z=m.vertices.T.copy();y=abs(y)
def smooth(s):
 s=np.clip(s,0,1)
 return s*s*(3-2*s)
# Transport the skin in deck coordinates with full displacement across all 12 recesses.
d=8*smooth((x-46)/23)*smooth((92-x)/8.6)*smooth((20-y)/4.5)
idx=np.where((d>0)&(z>h.ev(x,y)-3))[0]
nx=x[idx]-d[idx]
dz=h.ev(nx,y[idx])-h.ev(x[idx],y[idx])
m.vertices[idx,0]=nx
m.vertices[idx,2]+=dz
# Relax stretched side and tail transition triangles, protecting the recesses.
from scipy.sparse import csr_matrix
f=m.faces
a1,b1=f.ravel(),np.roll(f,1,axis=1).ravel()
A=csr_matrix((np.ones(len(a1)),(a1,b1)),shape=(len(x),len(x)))[idx]
w=.65*np.maximum(smooth((y[idx]-15.16)/.55),smooth((x[idx]-83.1)/.8))*smooth((20-y[idx])/.7)*smooth((92-x[idx])/1.2)*smooth((x[idx]-46)/5)
for k in range(18):m.vertices[idx]+=w[:,None]*((A@m.vertices)/A.sum(axis=1).A-m.vertices[idx])
print('Deck vertices',len(idx),'rise for full shift',np.percentile(dz[d[idx]==8],[0,50,100]),flush=True)
dest=Path('out/V125-shell.stl')
m.export(dest)
n=t.load(dest)
print(n.is_volume,n.body_count,len(n.faces),n.area_faces.min(),n.bounds,flush=True)
assert n.is_volume and n.body_count==1 and n.area_faces.min()>0 and len(n.faces)==696000
print(hashlib.sha256(dest.read_bytes()).hexdigest())
