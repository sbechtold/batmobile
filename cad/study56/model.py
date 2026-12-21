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
# V55 has 107 rings plus a half ring closing each tip. The first
# 13 stations may have recycled Blender indices. Retain the root there.
base=coords(body)
key=body.data.shape_keys.key_blocks[1]
out=np.empty_like(base)
key.data.foreach_get('co',out.ravel())
original=out.copy()
N=152
size=107*2*N+N+1
for j,sign in enumerate([-1,1]):
 for i in range(14,109):
  start=len(base)-(2-j)*size+(i-1)*2*N
  sl=slice(start,start+(2*N if i<108 else N+1))
  xyz=base[sl].astype(float)
  x,y,z=xyz.T
  assert np.all(sign*y>26)
  u=min(1,i/96)
  phi=max(0,i-96)*np.pi/24
  side=np.sign(np.arange(len(z))-N)
  side[0]=0
  q=side*np.cos(phi)
  # Lift each rib inboard of the edge. Taper toward the outside
  # and grow a thin lateral point instead of a uniform collar.
  outer=ease((q+.65)/1.65)
  bands=0
  for n,level in enumerate([27.7,34.6,41.5,48.8]):
   high=35.0+1.4*n
   arch=3.55*np.exp(-((abs(y)-high)/4.75)**2)-1.4
   dz=z-level-arch+2.3*(1-u)**2
   half=1.85-.36*outer
   bands+=np.maximum(0,1-np.sqrt(dz**2+.012)/half)
  bands*=ease((u-.13)/.61)*ease((z-23)/4)*ease((52-z)/1.6)
  dx=3.15*np.sin(phi)*bands
  dy=q*(1.65+1.75*outer*ease((u-.48)/.52))*bands
  delta=np.stack([dx,sign*dy,-1.22*outer*bands*ease((u-.52)/.48)],1)
  out[sl]+=ease((u-.14)/.16)*(xyz+delta-out[sl])
key.data.foreach_set('co',out.ravel())
key.name='Arched ribs'
body.data.update()
bpy.context.view_layer.update()
print('CHECK changed rib vertices',np.sum(np.any(out!=original,axis=1)))
coverage('V56')
views('new')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V56-study.blend'),compress=True)
