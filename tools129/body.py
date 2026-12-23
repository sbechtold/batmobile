from pathlib import Path
import numpy as np, vtk, trimesh as t,hashlib
from scipy.interpolate import RectBivariateSpline,CubicSpline
from scipy.ndimage import gaussian_filter1d
src=Path('out/V128-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='f9ba8e44cd67073494cedc927b170e060425b9d3790b07eac6c5eb9fcbec77fb'
r=vtk.vtkSTLReader();r.SetFileName(str(src));r.Update()
loc=vtk.vtkStaticCellLocator();loc.SetDataSet(r.GetOutput());loc.BuildLocator()
def top(x,y):
 p=[0.]*3
 assert loc.IntersectWithLine([x,y,60],[x,y,0],1e-8,vtk.mutable(0.),p,[0.]*3,vtk.mutable(0),vtk.mutable(0))
 return p[2]
def step(q):
 s=np.clip(q,0,1)
 return s*s*(3-2*s)
# A continuous family of longitudinal profiles across both shoulders.
u=np.linspace(75.6,94.6,96)
w=np.arange(0,19,.2)+.001
grid=np.array([[top(i,j) for j in w] for i in u])
skin=RectBivariateSpline(u,w,grid)
start=CubicSpline([0,4,8,12,15,18],[-.49,-.50,-.50,-.48,-.44,-.41],bc_type='clamped')(w)
end=CubicSpline([0,4,8,10,12,15,18],[-.61,-.63,-.68,-.70,-.65,-.51,-.39],bc_type='clamped')(w)
s=((u-u[0])/19)[:,None]
target=grid[0]+(grid[-1]-grid[0])*s*s*(3-2*s)+19*s*(1-s)*((1-s)*start-s*end)
dz=gaussian_filter1d(target-grid,5.2,axis=1)
field=RectBivariateSpline(u,w,dz)
m=t.load(src)
x,y,z=m.vertices.T.copy()
y=abs(y)
ids=np.flatnonzero((x>75.6)&(x<94.6)&(y<17.5)&(z>16.3))
a,b,h=x[ids],y[ids],z[ids]
weight=step((a-75.6)/1.55)*step((94.6-a)/2)*step((17.5-b)/6.5)*step((h-skin.ev(a,b)+1.35)/1.15)*step((h-16.3)/1.6)
move=field.ev(a,b)*weight
m.vertices[ids,2]+=move
print('Z displacement range',move.min(),move.max(), 'peak cut at',a[move.argmin()],b[move.argmin()])
out=Path('out/V129-shell.stl')
m.export(out)
print(hashlib.sha256(out.read_bytes()).hexdigest())
