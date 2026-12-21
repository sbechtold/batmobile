"""One closed relief per fin, in coordinates measured down from the actual ridge."""
from pathlib import Path
import bpy,sys,numpy as np
from mathutils.bvhtree import BVHTree
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
P=Path(sys.argv[-1]).resolve()
body=bpy.data.objects['Circle_Circle.002']
tree=BVHTree.FromObject(body,bpy.context.evaluated_depsgraph_get())
def ease(u):
 u=np.clip(u,0,1)
 return u*u*(3-2*u)
X=np.arange(60.,111.51,.125)
H=[max(p.z for y in np.arange(30.15+.196*(x-45)-2,30.15+.196*(x-45)+2,.075)
       if (p:=tree.ray_cast((x,y,65),(0,0,-1))[0])) for x in X]
crown=CubicSpline(X,gaussian_filter1d(H,3))
# Cyclic sections from the inner root, around the aft point and back along the outside.
# Each station interpolates location along the sweep and signed half-width.
# Index 8 is the common endpoint of both flanks. Sample it exactly.
knots=np.array([[0,0],[.06,-.14],[.28,-.46],[.59,-.78],[.79,-.91],[.86,-.87],
 [.924,-.65],[.973,-.29],[1,0],[.973,.29],[.924,.65],[.86,.87],[.79,.91],
 [.59,.78],[.28,.46],[.06,.14],[0,0]])
n=192
phase=np.arange(n)/12
u,v=CubicSpline(np.arange(len(knots)),knots,bc_type='periodic')(phase).T
# Linear last sections converge at a vertex instead of rolling over a broad cap.
tip=np.abs(phase-8)<=1
u[tip]=1-.027*np.abs(phase[tip]-8)
v[tip]=.29*(phase[tip]-8)
stations=np.array([6.1,13.1,20.1])
D=np.unique(np.r_[np.linspace(1.4,24.5,325),stations])[:,None]
dist=np.min(abs(D-stations),axis=1)[:,None]
rib=np.maximum(0,1-(np.hypot(dist,.13)-.13)/3.65)**1.82
point=np.maximum(0,1-dist/3.6)**1.6
fade=ease((D-1.4)/4.6)*ease((24.2-D)/4.55)
start=60+1.19*D
end=111.63-.47*D+.004*D**2 + fade*(1.97+2.59*point)-5.5*(1-fade)
x=start+u*(end-start)
# Concentrate the aft extension at the spine. Pull the shoulders forward.
x-=fade*point*ease((u-.74)/.22)*(1.72*np.abs(v)+.90*ease((12-D)/6))
line=30.15+.196*(x-45)
y=line-.09*D-.39*fade*u + v*(.5+fade*(3.25+1.42*rib))
# Warp all stations through the same height field to keep their arcs nested.
c=37.85+.167*(x-94)
offset=(y-c)/7
z=crown(np.minimum(x,111.5))-D-2.5*(1-ease((x-70)/30))-ease((x-88)/22)*(5.8*offset**2-3.0*offset**4)
V=np.stack((x,y,z),axis=2).reshape(-1,3)
F=[]
for j in range(len(D)-1):
 for k in range(n):
  p=j*n+k;q=j*n+(k+1)%n
  F.append((p,p+n,q+n,q))
for base in (0,(len(D)-1)*n):
 for k in range(n//2):
  strip=list(dict.fromkeys(base+l%n for l in (k,k+1,-k-1,-k)))
  F.append(tuple(strip if not base else strip[::-1]))
m=bpy.data.meshes.new('Crown-following rib relief')
m.from_pydata(V.tolist(),[],F);m.update()
o=bpy.data.objects.new('V76 swept ribs',m)
bpy.context.collection.objects.link(o)
for p in m.polygons:p.use_smooth=True
for mat in body.data.materials:m.materials.append(mat)
o.color=body.color
o.modifiers.new('XZ symmetry','MIRROR').use_axis=(False,True,False)
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V76-study.blend'),compress=True)
