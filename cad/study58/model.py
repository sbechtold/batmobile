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
def survey(label):
 t=BVHTree.FromObject(body,bpy.context.evaluated_depsgraph_get())
 for X in (66,75,87,96,102,108,110,112,113,115,117):
  h=[p.z for i in range(260,490) if (p:=t.ray_cast((X,i/10,65),(0,0,-1))[0])]
  if h: print('CHECK',label,'station',X,'height',round(max(h),2))
survey('V57')
a=coords(body)
x,y,z=a.astype(float).T
s=abs(y)
# Pin the lower fillet and the quarter behind the wheel.
w=ease((x-55)/24)*ease((x+1.5*z-119)/14)*ease((np.hypot(x-66.875,z-15.125)-20)/6)*ease((s-25)/5)*ease((z-27)/12)*ease((46-s)/4)
v=a.copy()
# Crest ahead of the trailing edge and slope down to a short bevel.
c=ease((z-33)/19)
v[:,2]+=w*c*(2.05*np.exp(-((x-96)/24)**2)-.49*ease((x-101)/14)-2.75*ease((x-112.5)/5))
# Outward sweep with a concave inside face at the root.
v[:,1]+=np.sign(y)*w*(2.85*((z-31)/21)**2-.45)
# Shorten the upper overhang while retaining a small projecting tip.
v[:,0]+=w*ease((x-83)/30)*(1.55-6.9*ease((z-28)/20)+1.2*ease((z-47)/5))
put(body,v)
bpy.context.view_layer.update()
survey('V58')
coverage('V58')
views('new')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V58-study.blend'),compress=True)
