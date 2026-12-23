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
def top(u,w):
 p=[0.]*3
 loc.IntersectWithLine([u,w,60],[u,w,-1],1e-8,vtk.mutable(0.),p,[0.]*3,vtk.mutable(0),vtk.mutable(0))
 return p[2]
u=np.arange(47,100,.25)+.004
w=np.arange(0,25,.25)+.002
grid=np.array([[top(a,b) for b in w] for a in u])
surface=RectBivariateSpline(u,w,grid)
# Fair the crown and shoulders along the length of the deck, masking slot mouths.
weights=1-step((u[:,None]-58)/2)*step((77-u[:,None])/2)*step((16-w[None,:])/.75)
weights*=step((97-u[:,None])/1.8)
fair=RectBivariateSpline(u,w,gaussian_filter(grid*weights,(7,5))/np.maximum(gaussian_filter(weights,(7,5)),1e-8))
skin=surface.ev(X,Y)
outer=step((Z-skin+1.8)/1.5)*step((Z-11.65)/2.4)
blend=step((X-50)/10)*step((22.45-Y)/3.15)*(1-(1-step((X-75.5)/7))*(1-step((Y-15.4)/3.8)))
fairing=(fair.ev(X,Y)-Z)*step((94-X)/5)*.94
# Twin rounded shoulders rise beside the exhaust, narrowing to the front.
s=step((X-72)/21)
center=16.0-2.1*s
width=3.8+1.45*s
roll=5.1*s*np.exp(-((Y-center)/width)**2)*step((Y-8.6)/5.3)*step((98.8-X)/3.95)
crown=.72*np.exp(-((X-84)/6)**2-(Y/8)**2)*step((94-X)/5)
rise=outer*blend*(fairing+roll+crown+0.38*np.exp(-((Y-16)/4)**2-((X-77)/10)**2))
v[idx,2]+=rise
# Relax only the outer shoulder transitions and the rolled edge.
from scipy.sparse import csr_matrix
f=m.faces
a,b=f.ravel(),np.roll(f,1,axis=1).ravel()
A=csr_matrix((np.ones(len(a)),(a,b)),shape=(len(x),len(x)))[idx]
weight=.47*blend*outer*step((X-58)/10)*step((98.7-X)/.7)*step((Z-12.0)/1.5)
weight*=np.maximum(step((Y-8.7)/2.7),step((94-X)/6))
for i in range(8):
 v[idx]+=weight[:,None]*((A@v)/A.sum(axis=1).A-v[idx])
print('Displacement mm',rise.min(),rise.max())
out=Path('out/V126-shell.stl')
m.export(out)
n=t.load(out)
print(n.is_volume,n.body_count,len(n.faces),n.area_faces.min(),n.bounds)
assert n.is_volume and n.body_count==1 and n.area_faces.min()>0 and len(n.faces)==696000
print(hashlib.sha256(out.read_bytes()).hexdigest())
