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
# t advances down the blade. Integer sections trace the three crests.
# Separate the inner return and the outer flank, with a shared outboard point.
n=240
a=np.arange(n)/15
path=np.array([[0,0],[.12,-.22],[.4,-.61],[.60,-.94],[.74,-1.1],
 [.84,-1.05],[.897,-.8],[.935,-.25],[1,.91],[.95,.917],[.88,.96],[.79,.98],[.66,.98],[.47,.91],[.26,.54],[.08,.17],[0,0]])
u,v=CubicSpline(np.arange(17),path,bc_type="periodic")(a).T
# Sharp distal chord. Keep the last stretch on each flank straight in plan.
for i in [7,8]:
 k=(a>=i)&(a<=i+1)
 u[k],v[k]=(path[i]+(a[k,None]-i)*(path[i+1]-path[i])).T
D=(np.arange(9,424)/100.)[:,None]
dist=np.min(abs(D-np.arange(1,4)),axis=1)[:,None]
rib=np.maximum(0,1-dist/.51)**1.64
fade=ease((D-.09)/.81)*ease((4.23-D)/1.23)
start=57+5.7*D
end=112.3-4.3*D+.26*D**2+fade*(-2.97+3.67*rib)-4*(1-fade)
x=start+u*(end-start)
line=30.15+.196*(x-45)-.64*D
# Place most of the width on the inner side, rounding into a narrow outer edge.
y=line+v*(.54+fade*(3.38+2.00*rib*ease((u-.12)/.47)))-.72*fade*u+ease((D-1)/2)*fade*1.41*ease((v-.06)/.5)*(1-ease((u-.57)/.4))
# In rear projection, bow up near the inboard third and descend to the tip.
# In side projection, let the roots follow the rising line above the tire.
z=crown(np.clip(x,60,111.5))-D*7.24-1.9*(1-ease((x-72)/24))
z+=fade*(1.48-2.93*(v+.27)**2)*ease((u-.36)/.65)
# Ease the lower arch into the fender and keep the crown reveal small.
x+=ease((u-.8)/.18)*(.08*ease((1.2-D)/.4)*ease((D-.12)/.50) + .28*fade*(1-rib)*(1-ease((v-.08)/.56)))
z-=ease((D-2.35)/.75)*ease((u-.70)/.25)*1.55
z+=ease((x-62)/13)*ease((103-x)/29)*fade*(D*1.61-1.26)
# Side reference. Parabolic sweeps with the lowest crest falling toward the lamp.
crest=54.65-6.74*D-.0084*(x-(95-5.7*D))**2
w=ease((v+.18)/1.05)*ease((x-57)/8)*fade
z+=w*(crest-z)
# Recess only the covered trailing edge.
m=body.data
xyz=np.empty((len(m.vertices),3),"f")
m.vertices.foreach_get("co",xyz.ravel())
xx,yy,zz=xyz.T
xx-=ease((xx-85)/17)*ease((zz-21)/10)*ease((54-zz)/8)*ease((abs(yy)-29)/5)*6.9
body.shape_key_add(name="Basis")
key=body.shape_key_add(name="Scallop clearance")
key.data.foreach_set("co",xyz.ravel())
key.value=1.0
m.update()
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
o=bpy.data.objects.new('V77 swept ribs',m)
bpy.context.collection.objects.link(o)
for p in m.polygons:p.use_smooth=True
for mat in body.data.materials:m.materials.append(mat)
o.color=body.color
o.modifiers.new('XZ symmetry','MIRROR').use_axis=(False,True,False)
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V77-study.blend'),compress=True)
