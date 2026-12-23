from pathlib import Path
import hashlib,numpy as np,trimesh as t,vtk
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import gaussian_filter
src=Path('out/V125-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='6d92425f7d7c774de01ba16138ac9c63d90a2b0073dfca1679a77b4f786dd977'
m=t.load(src)
v=m.vertices
x,y,z=v.T.copy()
y=abs(y)
def step(a):
 s=np.clip(a,0,1)
 return s*s*(3-2*s)
# Freeze whole triangles touching the inner fin root boundary, and the vent field.
protect=np.unique(m.faces[(y[m.faces]>=22.5).any(1)])
mask=(x>50)&(x<98.8)&(y<22.45)&(z>11.65)
mask[protect]=False
idx=np.flatnonzero(mask)
X,Y,Z=x[idx],y[idx],z[idx]
r=vtk.vtkSTLReader();r.SetFileName(str(src));r.Update()
loc=vtk.vtkStaticCellLocator();loc.SetDataSet(r.GetOutput());loc.BuildLocator()
# Sloped coordinates follow the deck toward the nozzle.
def top(u,w):
 p=[0.]*3
 loc.IntersectWithLine([.8*u+60,w,-.6*u+80],[.8*u,w,-.6*u],1e-8,vtk.mutable(0.),p,[0.]*3,vtk.mutable(0),vtk.mutable(0))
 return .6*p[0]+.8*p[2]
u=np.arange(15,74,.25)+.002
w=np.arange(0,24,.25)+.002
grid=np.array([[top(a,b) for b in w] for a in u])
surface=RectBivariateSpline(u,w,grid)
# Omit vent interiors from local fits by applying the mask after the last slot.
fair=RectBivariateSpline(u,w,gaussian_filter(grid,(7,4)))
U=.8*X-.6*Z
H=.6*X+.8*Z
outer=step((H-surface.ev(U,Y)+1.4)/1.15)*step((Z-11.65)/2.3)
blend=step((X-51)/8)*step((20.1-Y)/2.4)*(1-(1-step((X-75.5)/6))*(1-step((Y-15.4)/2.5)))
end=62.7+6.3*step((Y-2)/16)
weight=outer*blend*step((end-U)/9)
from scipy.sparse import csr_matrix
f=m.faces
a,b=f.ravel(),np.roll(f,1,axis=1).ravel()
A=csr_matrix((np.ones(len(a)),(a,b)),shape=(len(x),len(x)))[idx]
W=(weight*step((19.7-Y)/2.9))[:,None]*.44*step((54-U)/10)[:,None]
for i in range(6):v[idx]+=W*((A@v)/A.sum(axis=1).A-v[idx])
x1,y1,z1=v[idx].T.copy()
u1=.8*x1-.6*z1
h1=.6*x1+.8*z1
y1=abs(y1)
# Wide continuous roll with zero slope at the outer blend.
roll=1.76*np.exp(-((y1-11.95)/4.6)**2-((u1-54)/10.5)**2)*step((19.6-y1)/5.8)
h2=fair.ev(u1,y1)+roll+.30*np.exp(-((u1-54)/6)**2-(y1/7)**2)
reference=RectBivariateSpline(u,w,gaussian_filter(grid,(1.55,1.55)))
base=h1+step((u1-45)/9)*(reference.ev(u1,y1)-h1)
move=weight*(h2-base)
# Blend surface normals at the lip with a narrow kernel that stops before the nozzle.
lip=RectBivariateSpline(u,w,gaussian_filter(grid,(3.9,3.4)))
limit=62.75+5.55*step((Y-2)/12)
ring=outer*step((limit-U)/2.4)*step((U-54)/4)*step((18-Y)/4)
move+=ring*(lip.ev(u1,y1)-base)*(1-weight)
v[idx,0]+=.6*move
v[idx,2]+=.8*move
# Redistribute thin triangles left by the earlier louver shift on both side slopes.
side=step((Y-15.4)/2)*step((21.65-Y)/1.55)*step((X-54)/6)*step((86-X)/7)*outer
for k in range(16):
 delta=(A@v)/A.sum(axis=1).A-v[idx]
 v[idx]+=.49*side[:,None]*delta
a1,a2,a3=v[idx].T.copy()
uu=.8*a1-.6*a3
hh=.6*a1+.8*a3
vv=abs(a2)
offset=1.76*np.exp(-((vv-11.95)/4.6)**2-((uu-54)/10.5)**2)*step((19.6-vv)/5.8)
dh=(fair.ev(uu,vv)+offset-hh)*side
v[idx,0]+=.6*dh
v[idx,2]+=.8*dh
# Fit the transverse slopes near the roots with fixed seam positions.
from scipy.sparse.linalg import spsolve
newx,newy,newz=v.T.copy()
uu=.8*newx-.6*newz
hh=.6*newx+.8*newz
active=idx[side>.02]
selected=np.zeros(len(x),bool)
selected[active]=True
ff=f[selected[f].any(axis=1)]
uu0,yy0=uu[ff],abs(newy[ff])
du=np.roll(uu0,-1,axis=1)-np.roll(uu0,1,axis=1)
dy=np.roll(yy0,-1,axis=1)-np.roll(yy0,1,axis=1)
area=(uu0*dy).sum(axis=1)
scale=1/np.maximum(.003,abs(area))**.58
goal=fair.ev(uu,abs(newy))+1.76*np.exp(-((abs(newy)-11.95)/4.6)**2-((uu-54)/10.5)**2)*step((19.6-abs(newy))/5.8)
goal=goal-hh
mat=csr_matrix((len(active),len(active)))
rhs=np.zeros(len(active))
for D in (du,dy):
 B=csr_matrix(((D*scale[:,None]).ravel(),(np.arange(len(ff)).repeat(3),ff.ravel())),shape=(len(ff),len(x)))
 C=B[:,active]
 mat+=C.T@C
 rhs+=C.T@(B@goal)
from scipy.sparse import diags
delta=spsolve(mat+diags(.08/side[side>.02]),rhs)
v[active,0]+=.6*delta
v[active,2]+=.8*delta
out=Path('out/V127-shell.stl')
m.export(out)
print(hashlib.sha256(out.read_bytes()).hexdigest())
n=t.load(out)
print(n.is_volume,n.body_count,len(n.faces),n.area_faces.min(),n.bounds)
assert n.is_volume and n.body_count==1 and n.area_faces.min()>0 and len(n.faces)==696000
