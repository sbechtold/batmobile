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
 render(prefix+'angle',(225,-119,87),(83,0,26),115,(1400,850))
 render(prefix+'side',(67,-300,28),(67,0,28),127,(1400,690))
 render(prefix+'top',(69,0,300),(69,0,0),116,(1400,1250))
views('old')
v=before[body.name].copy()
x,y,z=v.copy().T
s=np.abs(y)
r=np.hypot(x-66.88,z-15.125)
# Roll the outside face into the rib roots. Keep lip XZ and lamp locations anchored.
w=ease((x-28)/19)*ease((s-34)/15)*ease((z-16)/22)*ease((44-z)/7)
v[:,1]-=np.sign(y)*w*(.65+.105*(z-16)+4.1*ease((x-72)/25))
v[:,0]-=w*ease((x-86)/18)*3.7
put(body,v)
bpy.context.view_layer.update()
for n,old in before.items():
 d=coords(bpy.data.objects[n])-old
 if d.any():
  changed=np.any(d!=0,axis=1)
  assert n==body.name and np.all((x[changed]>28)&(s[changed]>34)&(z[changed]>16)&(z[changed]<44))
  print('CHECK moved',changed.sum(),'max mm',np.max(np.linalg.norm(d,axis=1)))
assert np.array_equal(v[r<18.8][:,[0,2]],before[body.name][r<18.8][:,[0,2]])
mesh=body.data
mesh.calc_loop_triangles()
idx=np.empty(len(mesh.loop_triangles)*3,'i')
mesh.loop_triangles.foreach_get('vertices',idx)
idx=idx.reshape(-1,3)[changed[idx.reshape(-1,3)].any(axis=1)]
def normals(a):
 p,q,u=a[idx].transpose(1,0,2)
 return np.cross(q-p,u-p)
a,b=normals(before[body.name]),normals(v)
print('CHECK affected triangles',len(a),'normal reversals',np.sum((a*b).sum(axis=1)<0),'collapsed',np.sum(np.linalg.norm(b,axis=1)==0))
print('CHECK mesh objects',len(before),'other objects unchanged, protected coordinates unchanged')
views('new')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V52-study.blend'),compress=True)
