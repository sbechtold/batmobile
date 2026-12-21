import sys,bpy,numpy as np
from pathlib import Path
P=Path(sys.argv[-1]).resolve()
sc=bpy.context.scene
cam=sc.camera
from mathutils import Vector
def render(n,loc,tgt,scale,res):
 cam.location=loc
 cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler()
 cam.data.ortho_scale=scale
 sc.render.resolution_x,sc.render.resolution_y=res
 sc.render.filepath=str(P/(n+'.png'))
 bpy.ops.render.render(write_still=True)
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
def views(prefix):
 render(prefix+'rear',(300,0,36),(77,0,26),108,(1400,780))
 render(prefix+'angle',(225,-119,87),(83,0,26),121,(1400,850))
 render(prefix+'side',(67,-300,28),(67,0,28),127,(1400,690))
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
from scipy.ndimage import gaussian_filter1d,map_coordinates
# Sample the outside in diagonal sections through the leading shoulder.
b=BVHTree.FromObject(body,bpy.context.evaluated_depsgraph_get())
def outside(X,Q):
 p=b.ray_cast((X,60,60-Q),(0,-1,-1))[0]
 return p.y if p else 0
xs=np.arange(16,65.01,.2)
qs=np.arange(-10,11.01,.1)
grid=np.array([[outside(X,Q) for Q in qs] for X in xs])
# A monotone longitudinal envelope fills only the inward return.
start=60
base=grid.copy()
base[:start]=grid[start]-.025*(28-xs[:start,None])
patch=gaussian_filter1d(np.maximum.accumulate(base,axis=0),19,axis=0)
q=y-z
uv=[(x-16)*5,(q+10)*10]
hit=map_coordinates(grid,uv,order=1)
desired=map_coordinates(gaussian_filter1d(patch,6,axis=1),uv,order=3)
w=ease((x-28)/5)*ease((54-x)/8)*ease((q+8.7)/2.5)*ease((7-q)/6)
w*=ease((.85-abs(hit-y))/.65)*ease((np.hypot(x-66.875,z-15.125)-20)/3)
delta=w*(desired-y)
v=a.copy()
v[:,1]+=delta
v[:,2]+=delta
print('CHECK edited master vertices',sum(delta!=0),'max shift mm',round(max(abs(delta))*2**.5,3))
put(body,v)
bpy.context.view_layer.update()
coverage('V64')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V64-study.blend'),compress=True)
