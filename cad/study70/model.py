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
from scipy.interpolate import CubicSpline,BPoly
from scipy.ndimage import gaussian_filter1d
# Sample the actual crown, including its small crosswise offsets.
tree=BVHTree.FromObject(body,bpy.context.evaluated_depsgraph_get())
def crown(X):
 c=30.15+.196*(X-45)
 return max(tree.ray_cast((X,y,70),(0,0,-1))[0].z for y in np.arange(c-1.5,c+1.51,.035))
grid=np.arange(32,103,.125)
base=CubicSpline(grid,gaussian_filter1d([crown(t) for t in grid],3))
def rise(x):return 39.79+.31*(x-40)
# Match position, tangent and curvature at the start and end of the bend.
bend=BPoly.from_derivatives([78,100],[[rise(78),.31,0],[55.344,.006,-.014]])
def dz(x,y,z):
 u=np.clip(x,34,100)
 target=np.where(u<78,rise(u),bend(u))
 h=base(u)
 dist=y-(30.15+.196*(x-45))
 w=ease((x-36)/9)*ease((100-x)/5)*ease((z-33)/4)
 w*=ease((z-h+7)/5.5)*ease((6-abs(dist))/3.5)*ease((y-23)/3)
 w*=ease((np.hypot(x-66.875,z-15.125)-20)/3)
 return (target-h)*w
a=coords(body).astype(float)
d=dz(*a.T)
m=body.data
ids=np.empty(len(m.loops),np.int32)
m.loops.foreach_get('vertex_index',ids)
old=np.empty((len(ids),3),np.float32)
m.corner_normals.foreach_get('vector',old.ravel())
# Transport the existing loop normals with the local vertical deformation.
g=np.column_stack([(dz(*(a+t).T)-dz(*(a-t).T))/.02 for t in np.eye(3)*.01])
n=old-g[ids]*(old[:,2]/(1+g[ids,2]))[:,None]
n/=np.maximum(1e-10,np.linalg.norm(n,axis=1)[:,None])
print('CHECK Z shift range mm',d.min(),d.max(),'min vertical scale',min(1+g[:,2]))
assert min(1+g[:,2])>.5
a[:,2]+=d
put(body,a)
m.normals_split_custom_set(n.tolist())
bpy.context.view_layer.update()
coverage('V70')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V70-study.blend'),compress=True)
