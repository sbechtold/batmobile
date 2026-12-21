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
# Fair one quarter. Protect the tire cavity and hold the V61 crest.
from mathutils import Matrix
s=abs(y)
b=BVHTree.FromObject(body,bpy.context.evaluated_depsgraph_get())
stations=np.arange(32.,112.51,.25)
H=np.interp(x,stations,[max(p.z for i in range(260,460) if (p:=b.ray_cast((X,i/10,65),(0,0,-1))[0])) for X in stations])
w=ease((x-31)/16)*ease((108-x)/8)*ease((y-23)/5)*ease((45-y)/8)
w*=ease((z-21)/9)*ease((np.hypot(x-66.875,z-15.125)-19)/4)*ease((H-z-1.35)/3.2)
edges=np.empty(2*len(body.data.edges),np.int32)
body.data.edges.foreach_get('vertices',edges)
i,j=edges.reshape(-1,2).T
i,j=np.r_[i,j],np.r_[j,i]
use=w[i]>0
i,j=i[use],j[use]
ids,idx=np.unique(i,return_inverse=True)
count=np.bincount(idx)[:,None]
v=a.astype(float)
w*=.24+.76*ease((x-58)/32)
w*=.4+.6*ease((z-29)/8)+.55*ease((x-90)/8)*ease((36-z)/6)
for _ in range(54):
 avg=np.column_stack([np.bincount(idx,weights=v[j,k]) for k in range(3)])/count
 v[ids]+=.44*w[ids,None]*(avg-v[ids])
# Carry the trailing lip down to the body with an easing radius.
X,Y,Z=v.T
r=ease((X-87)/12)*ease((108-X)/5)*ease((Y-26)/7)*ease((46-Y)/6)
r*=ease((Z-18)/6)*ease((38-Z)/10)
v[:,0]+=1.82*r*np.exp(-((Z-24.7)/3.6)**2)
v[:,1]+=.29*r*(Y-36.4)*np.exp(-((Z-25.2)/5.8)**2)
print('CHECK active vertices',len(ids),'max shift mm',np.linalg.norm(v-a,axis=1).max())
# Broaden the concave root, limiting erosion at the convex perimeter.
normal=np.empty(len(a)*3,np.float32)
body.data.vertices.foreach_get("normal",normal)
n=normal.reshape(-1,3)[ids]
for _ in range(85):
 avg=np.column_stack([np.bincount(idx,weights=v[j,k]) for k in range(3)])/count
 delta=avg-v[ids]
 dot=(delta*n).sum(1)
 v[ids]+=.38*(w*ease((x-49)/14))[ids,None]*(delta-.92*np.minimum(dot,0)[:,None]*n)
put(body,v)
# Retain positive Y as master. Use shared meshes for paired parts.
pairs={'rim':'rim.001','rim.002':'rim.003','front-tire':'front-tire.001','tire':'tire.001','Flush gun door -1':'Flush gun door 1'}
reflection=bpy.data.objects.new("XZ reflection",None)
sc.collection.objects.link(reflection)
reflection.scale=(1,-1,1)
for o in list(sc.objects):
 if o.type!='MESH':continue
 if o.name in pairs:
  master=sc.objects[pairs[o.name]]
  o.data=master.data
  o.parent=reflection
  o.location=master.location
  o.rotation_euler=master.rotation_euler
  o.scale=master.scale
 elif o.name not in pairs.values():
  mod=o.modifiers.new('XZ symmetry | Y = 0','MIRROR')
  mod.use_axis=(False,True,False)
  mod.use_bisect_axis=(False,True,False)
  mod.merge_threshold=.00001
  mod.bisect_threshold=.00001
bpy.context.view_layer.update()
coverage('V62')
render('root',(126,-209,101),(76,-36,40),94,(1440,900))
render('inside',(168,-80,101),(84,36,41),93,(1440,900))
render('top',(69,0,300),(69,0,0),116,(1400,1250))
views('new')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V62-study.blend'),compress=True)
