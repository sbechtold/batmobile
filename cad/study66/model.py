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
a=coords(body)
x,y,z=a.astype(float).T
from scipy.ndimage import gaussian_filter,map_coordinates
b=BVHTree.FromObject(body,bpy.context.evaluated_depsgraph_get())
v=a.astype(float)
# Build a signed distance band and sample its filtered normals in millimeters.
# Move through intermediate fields to retain the existing mesh connectivity.
def fillet(low,high,blur,mask,offset):
 pitch=.5
 low=np.array(low,float)
 dims=np.rint((np.array(high)-low)/pitch).astype(int)+1
 def signed(P):
  p,n,_,dist=b.find_nearest(P)
  return dist if n.dot(Vector(P)-p)>0 else -dist
 field=np.fromiter((signed(low+pitch*np.array(ijk)) for ijk in np.ndindex(*dims)),float).reshape(dims)
 f=gaussian_filter(np.clip(field,-5,5),np.array(blur)/pitch)
 grad=np.gradient(f,pitch)
 ids=np.flatnonzero(mask>0)
 start=v[ids].copy()
 p=start.copy()
 for step in range(6):
  uv=((p-low)/pitch).T
  val=map_coordinates(f,uv,order=3)-offset
  g=np.column_stack([map_coordinates(c,uv,order=1) for c in grad])
  p-=g*(val/np.maximum((g*g).sum(1),.24))[:,None]*.7
 v[ids]+=mask[ids,None]*(p-start)
 print('CHECK region',low,'vertices',len(ids),'max displacement',np.linalg.norm(v[ids]-start,axis=1).max())
r=np.hypot(x-66.875,z-15.125)
front=ease((x-26)/10)*ease((70-x)/18)*ease((y-24)/4)*ease((42-y)/7)
front*=ease((z-29)/6)*ease((47-z)/5)*ease((r-20)/3)
front*=1-.96*ease((x-36)/16)*ease((z-36)/4)
rear=ease((x-79)/13)*ease((106-x)/3)*ease((y-27)/5)*ease((46-y)/5)
rear*=ease((z-18)/6)*ease((46-z)/12)*ease((r-20)/3)
fillet([19,18,23],[77,47,53],[3.5,1.15,1.15],front,.54)
fillet([72,20,12],[112,52,52],[2.55,2.15,2.75],rear,.61)
put(body,v)
bpy.context.view_layer.update()
coverage('V66')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V66-study.blend'),compress=True)
