import sys,bpy,numpy as np
from pathlib import Path
P=Path(sys.argv[-1]).resolve()
sc=bpy.context.scene
cam=sc.camera
from mathutils import Vector
from mathutils.bvhtree import BVHTree
body=bpy.data.objects['Circle_Circle.002']
def ease(v):
 t=np.clip(v,0,1)
 return t**3*(10-15*t+6*t*t)
def coords(o):
 v=np.empty(len(o.data.vertices)*3,'f')
 o.data.vertices.foreach_get('co',v)
 return v.reshape(-1,3)
def put(o,v):
 o.data.vertices.foreach_set('co',np.ascontiguousarray(v,dtype='f').ravel())
 o.data.update()
def coverage(label):
 t=BVHTree.FromObject(body,bpy.context.evaluated_depsgraph_get())
 for sign,name in [(-1,'tire'),(1,'tire.001')]:
  o=sc.objects[name]
  box=np.array([o.matrix_world@Vector(p) for p in o.bound_box])
  outer=max(sign*box[:,1])
  gaps=[]
  for X in np.linspace(min(box[:,0]),max(box[:,0]),155):
   # Check a vertical line beyond even the widest part of the tread.
   p=t.ray_cast((X,sign*(outer+.25),65),(0,0,-1))[0]
   if p is None or p.z<15.125+np.sqrt(max(0,15.125**2-(X-66.875)**2)): gaps.append(X)
  assert not gaps
  print("CHECK",label,name,'outer',round(outer,3),'stations missing 0.25 mm cover',len(gaps))
from scipy.interpolate import RectBivariateSpline
# Inner wall loft. Each row is a longitudinal station. Columns follow
# diagonal cross-section coordinates (Y+Z) relative to the deck slope.
loft=RectBivariateSpline([42,52,64,78,90,97,102],
 [21,23,25,27,30,34,38,42,47,51],[
 [20,22,24.1,25.5,27.0,28.7,30.4,32,34,36],
 [20,22.45,24.35,25.65,26.86,27.99,29.05,30.3,32,34],
 [20.4,22.7,24.48,25.85,27.16,28.16,29.1,30.05,31.6,33],
 [20.5,22.8,24.72,26.22,27.68,28.72,29.46,30.21,31.6,33],
 [20.4,22.7,24.61,26.24,27.98,29.25,30.06,30.85,32.1,33.4],
 [20.4,22.5,24.26,25.97,28.05,29.6,30.42,31.28,32.55,33.8],
 [20.6,22.6,24.3,26.05,28.4,30.1,31.15,32.2,33.4,35]])
v=coords(body).astype(float)
x,y,z=v.T
s=y+z-51.55+.36*x
target=loft.ev(x,s)
r=target-y
w=ease((x-43)/12)*ease((101-x)/5)*ease((s-22.8)/4.5)*ease((50-s)/11)
w*=ease((4.6-abs(r))/1.9)*ease((y-22.75)/2.75)*ease((30.15+.196*(x-45)-y-1.6)/1.9)
w*=ease((z-14)/4)*ease((44-z)/6)*np.maximum(ease((np.hypot(x-66.875,z-15.125)-17)/2),ease((31.22-y)/.8))
d=.975*r*w
print('CHECK adjusted',sum(abs(d)>.0001),'max movement',max(abs(d))*2**.5)
m=body.data
ids=np.empty(len(m.loops),np.int32)
m.loops.foreach_get('vertex_index',ids)
old=np.empty((len(ids),3),np.float32)
m.corner_normals.foreach_get('vector',old.ravel())
v[:,1]+=d
v[:,2]-=d
put(body,v)
# The normal follows the tangent planes of the loft inside the shoulder.
ds=loft.ev(x,s,dy=1)
n=np.column_stack([loft.ev(x,s,dx=1)+.36*ds,ds-1,ds])
n/=np.linalg.norm(n,axis=1)[:,None]
m.normals_split_custom_set((old+(n[ids]-old)*w[ids,None]).tolist())
bpy.context.view_layer.update()
# Recess the obsolete outer flange of the earlier roof under the new
# shoulder. Keep every vertex of the central intake and deck unchanged.
roof=bpy.data.objects['V43 windshield roof and scoop']
p=coords(roof).astype(float)
rx,ry,rz=p.T
fall=ease((rx-37)/8)*ease((abs(ry)-23)/4)
print("CHECK concealed flange count",sum(fall>0),"max original height",max(rz[fall>0]))
p[:,2]-=fall*4.5
put(roof,p)
bpy.context.view_layer.update()
coverage('V68')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V68-study.blend'),compress=True)
