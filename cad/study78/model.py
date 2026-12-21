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
 [.84,-1.05],[.90,-.8],[.943,-.25],[1,.91],[.95,.917],[.88,.96],[.79,.98],[.66,.98],[.47,.91],[.26,.54],[.08,.17],[0,0]])
u,v=CubicSpline(np.arange(17),path,bc_type="periodic")(a).T
# Sharp distal chord. Keep the last stretch on each flank straight in plan.
for i in [7,8]:
 k=(a>=i)&(a<=i+1)
 u[k],v[k]=(path[i]+(a[k,None]-i)*(path[i+1]-path[i])).T
# Depth is indexed from the crown. Four crests, including the upper lip.
D=(np.arange(-38,415)/100.)[:,None]
dist=np.min(abs(D-np.arange(4)),axis=1)[:,None]
rib=np.maximum(0,1-dist/.51)**1.64
fade=ease((D+.38)/.38)*ease((4.14-D)/1.14)
start=58+6*D
end=113.6-5.35*D+.42*D**2+fade*(-3.23+3.23*rib)-5*(1-fade)
end=np.where(D<0,113.6-13.3*(np.maximum(0,-D)/.38)**1.55,end)
x=start+u*(end-start)
line=30.15+.196*(x-45)-.58*D
span=fade*ease((u-.07)/.57)
y=line+v*((.26+span*(3.2+2.18*rib)*(.85+.15*ease(D/1.15))))-.56*span+1.45*ease((D-.7)/2)*span*ease((v-.06)/.5)*(1-ease((u-.57)/.4))
h=crown(np.clip(x,60,111.5))
# Spines follow crown tangency and open up as the web deepens.
z=h-3.04-D*(6.12+1.03*ease((x-71)/30))
offset=(y-line+.55)/5.5
z+=(1.02-2.4*(offset+.17)**2)*ease((x-84)/25)*ease((D+.38)/.55)
# Eliminate a lateral dip where a spine reaches the outer corner.
side=crown(np.clip(x,60,104))-2.85-D*6.6-(1.55+.62*D)*ease((u-.60)/.40)
z+=ease((v-.05)/.75)*ease((D+.38)/.38)*(side-z)
z-=.37*ease((u-.68)/.32)*ease((D-1)/2)
z-=.68*ease((D-1)/2)*ease((u-.55)/.45)
# Recess only the covered trailing edge.
m=body.data
xyz=np.empty((len(m.vertices),3),"f")
m.vertices.foreach_get("co",xyz.ravel())
xx,yy,zz=xyz.T
zz-=ease((xx-98)/13)*ease((zz-49)/5)*ease((abs(yy)-30)/6)*2.36
xx-=ease((xx-85)/17)*ease((zz-21)/10)*ease((56.1-zz)/4.6)*ease((abs(yy)-29)/5)*6.9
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
o=bpy.data.objects.new('V78 swept ribs',m)
bpy.context.collection.objects.link(o)
for p in m.polygons:p.use_smooth=True
for mat in body.data.materials:m.materials.append(mat)
o.color=body.color
o.modifiers.new('XZ symmetry','MIRROR').use_axis=(False,True,False)
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V78-study.blend'),compress=True)
