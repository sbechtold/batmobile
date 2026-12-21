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
  print('CHECK',label,name,'outer',round(outer,3),'stations missing 0.25 mm cover',len(gaps))
  if label=="V53": assert not gaps
coverage('V52')
v=before[body.name].copy()
x,y,z=v.copy().T
s=np.abs(y)
r=np.hypot(x-66.88,z-15.125)
# Lift width smoothly across the entire arch and fade ahead of the lamps.
arch=ease((x-31)/28)*ease((101-x)/24)*ease((s-34)/9)*ease((z-8)/19)*ease((41-z)/5)
v[:,1]+=np.sign(y)*arch*(3.87-.0043*(x-67)**2)
# Draw out the rib ends under the crest. Arc down over the trailing edge.
fin=ease((x+1.34*z-131)/10)*ease((x-70)/29)*ease((s-25)/6)*ease((z-20)/9)*ease((r-19)/7)
ridge=sum(np.exp(-((z-h-.045*(x-105))/1.65)**2) for h in [28.6,34.4,40.9,48.2])
v[:,1]+=np.sign(y)*fin*ease((48-z)/11)*(.16*(s-34)+1.25*ridge+2.75)
v[:,2]+=fin*(1.0-.035*(s-33)**2)*ease((47-z)/8)
v[:,0]+=fin*(.92*ridge-.75)*ease((x-98)/12)*ease((47-z)/5)
put(body,v)
bpy.context.view_layer.update()
for n,old in before.items():
 d=coords(bpy.data.objects[n])-old
 if d.any():
  changed=np.any(d!=0,axis=1)
  assert n==body.name and np.all((x[changed]>28)&(s[changed]>25)&(z[changed]>8))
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
assert np.all((a*b).sum(axis=1)>0)
print('CHECK affected triangles',len(a),'normal reversals',np.sum((a*b).sum(axis=1)<0),'collapsed',np.sum(np.linalg.norm(b,axis=1)==0))
print('CHECK mesh objects',len(before),'other objects unchanged, protected coordinates unchanged')
coverage("V53")
views('new')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V53-study.blend'),compress=True)
