import numpy as np,trimesh as t, vtk,hashlib
from scipy.ndimage import gaussian_filter
from scipy.interpolate import RectBivariateSpline
from pathlib import Path
src=Path('out/V127-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='7999407f2dc65bb5ec97e45efc58ba606230f96afcffe5b517cdb78d23ab61e2'
m=t.load(src)
v=m.vertices
x,y,z=v.T.copy()
y=abs(y)
def S(a):
 s=np.clip(a,0,1)
 return s*s*(3-2*s)
def band(v,a,b,d):return S((v-a)/d)*S((b-v)/d)
# Protect the outer wing and all of the high rear web, plus the lamps.
lock=((y>=24.8)&(x<88))|((y>=22.5)&(x>=88)&(z>=16.3))|(y>=31.8)
f=m.faces
freeze=np.unique(f[lock[f].any(1)])
r=vtk.vtkSTLReader();r.SetFileName(str(src));r.Update()
loc=vtk.vtkStaticCellLocator();loc.SetDataSet(r.GetOutput());loc.BuildLocator()
def top(a,b):
 p=[0.]*3
 loc.IntersectWithLine([a,b,60],[a,b,0],1e-8,vtk.mutable(0.),p,[0.]*3,vtk.mutable(0),vtk.mutable(0))
 return p[2]
def sample(a,b):
 return np.array([[top(i,j) for j in b] for i in a])
# Blend the crease on the inner wall of the valley into the descending trunk.
u=np.arange(32,67,.2)+.006
w=np.arange(12,27,.2)+.008
grid=sample(u,w)
height=RectBivariateSpline(u,w,grid)
fair=RectBivariateSpline(u,w,gaussian_filter(grid,(13,5.3)))
i=np.where((x>36)&(x<61)&(y>15)&(y<24.7)&(z>24))[0]
a,b,h=x[i],y[i],z[i]
outer=S((h-height.ev(a,b)+1.35)/1.2)
weight=outer*band(a,36,61,6)*band(b,15,24.38,2.5)
change=fair.ev(a,b)-h+.21*np.exp(-((a-45)/6)**2-((b-21.75)/1.75)**2)
v[i,2]+=weight*change
# Match a falling cubic at the last vent and the top of the nozzle arch.
u=np.arange(74.8,95.9,.2)+.002
w=np.arange(0,17,.2)+.003
grid=sample(u,w)
height=RectBivariateSpline(u,w,grid)
i=np.where((x>75.6)&(x<95.2)&(y<15)&(z>16))[0]
a,b,h=x[i],y[i],z[i]
s=(a-75.6)/19.6
target=33.85-8.95*s-4.95*s*s+2.34*s**3
delta=target-height.ev(a,0*b)
wt=S((h-height.ev(a,b)+1.45)/1.2)*band(a,75.6,95.2,2.1)*S((15-b)/10.5)
v[i,2]+=wt*(delta+.35*(height.ev(a,0*b)-height.ev(a,b))*np.exp(-(b/5)**2))
# Create a slim overhanging edge between the nozzle and the lamp pods.
i=np.where((x>94)&(z>=8.895)&(z<19)&(y>9.7)&(y<31.7))[0]
a,b,h=x[i],y[i],z[i]
outer=S((a-94.5)/3.6)
wt=outer*S((b-9.7)/5)*S((31.6-b)/4.8)*S((18.4-h)/4.8)
lip=10.85+.55*np.exp(-((b-13)/3)**2)-.6*S((b-25)/5)
v[i,0]+=wt*(.92*np.exp(-((h-lip)/1.96)**2)+.43*S((h-9)/3))
v[i,2]+=wt*(1.17*S((12.6-h)/3.7)-.96*band(h,10.2,18.4,3.9))
v[freeze]=np.column_stack([x[freeze],v[freeze,1],z[freeze]])
out=Path('out/V128-shell.stl')
m.export(out)
print(hashlib.sha256(out.read_bytes()).hexdigest())
