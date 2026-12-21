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
   # Check a longitudinal line beyond even the widest part of the tread.
   p=t.ray_cast((X,sign*(outer+.25),65),(0,0,-1))[0]
   if p is None or p.z<15.125+np.sqrt(max(0,15.125**2-(X-66.875)**2)): gaps.append(X)
  assert not gaps
  print("CHECK",label,name,'outer',round(outer,3),'stations missing 0.25 mm cover',len(gaps))
from scipy.interpolate import BPoly
# Trace the lower return into the rising edge, ending just below the point.
edge=BPoly.from_derivatives([24,30,46,52],[
 [101.734,.04,.11],[102.99,.249,.013],[108.61,.456,.013],[111.3,.41,.10]])
def dx(x,y,z):
 u=np.clip(z,24,52)
 ref=103.345+.348*(u-29)
 offset=(edge(u)-ref)*ease((u-24)/4)*ease((52-u)/3)
 return offset*ease((x-ref+12)/10)*ease((abs(y)-27)/8)
a=coords(body).astype(float)
d=dx(*a.T)
m=body.data
ids=np.empty(len(m.loops),np.int32)
m.loops.foreach_get('vertex_index',ids)
old=np.empty((len(ids),3),np.float32)
m.corner_normals.foreach_get('vector',old.ravel())
# Transport the existing loop normals with the local longitudinal deformation.
g=np.column_stack([(dx(*(a+t).T)-dx(*(a-t).T))/.02 for t in np.eye(3)*.01])
n=old-g[ids]*(old[:,0]/(1+g[ids,2]))[:,None]
n/=np.maximum(1e-10,np.linalg.norm(n,axis=1)[:,None])
print('CHECK X shift range mm',d.min(),d.max(),'min longitudinal scale',min(1+g[:,0]))
assert min(1+g[:,0])>.5
a[:,0]+=d
put(body,a)
m.normals_split_custom_set(n.tolist())
bpy.context.view_layer.update()
coverage('V71')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V71-study.blend'),compress=True)
