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
import bmesh
m=body.data
old=np.empty((len(m.loops),3),'f')
m.corner_normals.foreach_get('vector',old.ravel())
bm=bmesh.new()
bm.from_mesh(m)
N=bm.loops.layers.float_vector.new('transport')
R=bm.verts.layers.float.new('radial')
loop_ids=iter(range(len(old)))
for f in bm.faces:
 for l in f.loops:l[N]=old[next(loop_ids)]
def polar(v):
 x,y,z=v.co
 return np.hypot(x-66.875,z-15.125),np.arctan2(x-66.875,z-15.125),y
for v in bm.verts:v[R]=polar(v)[0]
def band(v):
 r,a,y=polar(v)
 return 17.7<r<20.7 and abs(a)<1.04 and y>32.6
bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if any(map(band,f.verts)) and len(f.verts)>3])
edges=[e for e in bm.edges if all(map(band,e.verts))]
print('CHECK segments',len(edges),len(bm.faces))
bmesh.ops.subdivide_edges(bm,edges=edges,cuts=5,use_grid_fill=True,use_single_edge=True)
for v in bm.verts:
 r,a,y=polar(v)
 if not band(v):continue
 w=ease((1.03-abs(a))/.25)*ease((y-32.65)/2.2)*ease((20.6-r)/1.1)
 if not w:continue
 # Interpolate in polar coordinates to recover curvature across each chord.
 radius=v[R]
 target=18.69+.055*ease((y-44)/2.4)+.27*ease((y-46.4)/1.2)
 shift=radius-r+(target-radius)*ease((19.1-radius)/.32)*ease((46.6-y)/2.5)
 v.co+=Vector((np.sin(a),0,np.cos(a)))*(w*shift)
bm.normal_update()
normals=[]
for f in bm.faces:
 for l in f.loops:
  n=l[N].copy()
  v=l.vert
  r,a,y=polar(v)
  if 27<y<33.2 and 14<r<22 and abs(a)<1.2:
   u=ease((1.2-abs(a))/.35)*ease((r-14)/2)*ease((22-r)/1.2)*ease((y-27)/1.5)*ease((33.2-y)/.28)
   n=n.lerp(Vector((.55*np.sin(a),1,.55*np.cos(a))).normalized(),u)
  if band(v):
   r,a,y=polar(v)
   w=ease((1.03-abs(a))/.25)*ease((y-32.65)/2.2)*ease((19.38-r)/.37)
   tilt=.04+.54*ease((y-46)/1.6)
   if y<44:tilt=0
   n=n.lerp(Vector((-np.sin(a),tilt,-np.cos(a))).normalized(),w)
  normals.append(n.normalized()[:])
bm.loops.layers.float_vector.remove(N)
bm.verts.layers.float.remove(R)
bm.to_mesh(m)
bm.free()
m.update()
m.normals_split_custom_set(normals)
bpy.context.view_layer.update()
coverage('V72')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V72-study.blend'),compress=True)
