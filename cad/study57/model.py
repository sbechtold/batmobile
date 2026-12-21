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
before={o.name:coords(o) for o in sc.objects if o.type=='MESH'}
def views(prefix):
 render(prefix+'rear',(300,0,36),(77,0,26),108,(1400,780))
 render(prefix+'angle',(225,-119,87),(83,0,26),121,(1400,850))
 render(prefix+'side',(67,-300,28),(67,0,28),127,(1400,690))
 render(prefix+'top',(69,0,300),(69,0,0),116,(1400,1250))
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
body.shape_key_clear()
a=coords(body)
x,y,z=a.T
s=abs(y)
D=x+1.5*z
r=np.hypot(x-66.875,z-15.125)
# Limit the blend to the joint and its runout above the taillights.
w=ease((D-119)/15)*ease((161-D)/16)*ease((s-24)/4)*ease((43-s)/5)*ease((z-18.9)/3.6)*ease((47-z)/4)*ease((r-19)/4)
v=a.astype(float)
v[:,0]-=3.2*ease((x-95)/10)*ease((42-z)/14)*w
mesh=body.data
ed=np.empty(len(mesh.edges)*2,'i')
mesh.edges.foreach_get('vertices',ed)
ed=ed.reshape(-1,2)
ed=ed[(w[ed]>0).any(axis=1)]
i,j=np.vstack([ed,ed[:,::-1]]).T
deg=np.bincount(i,minlength=len(a))
ids=np.flatnonzero(w)
for k in range(175):
 avg=np.stack([np.bincount(i,v[j,c],minlength=len(v))[ids] for c in range(3)],1)/deg[ids,None]
 v[ids]+=(avg-v[ids])*(.47*w[ids,None])
import subprocess
mesh.calc_loop_triangles()
tri=np.empty(len(mesh.loop_triangles)*3,"i")
mesh.loop_triangles.foreach_get("vertices",tri)
np.savez(P/"patch.npz",v=v,tri=tri.reshape(-1,3),ed=ed,w=w,src=a)
subprocess.run(["python", "cad/study57/blend.py",str(P)],check=True)
v=np.load(P/"fair.npy")
put(body,v)
bpy.context.view_layer.update()
coverage("V57")
print('CHECK peak movement',np.linalg.norm(v-a,axis=1).max())
views('new')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V57-study.blend'),compress=True)
