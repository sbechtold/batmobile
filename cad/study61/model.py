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
s=abs(y)
b=BVHTree.FromObject(body,bpy.context.evaluated_depsgraph_get())
stations=np.arange(32.,112.51,.25)
def section(X):
 H=max(p.z for i in range(260,460) if (p:=b.ray_cast((X,i/10,65),(0,0,-1))[0]))
 L=b.ray_cast((X,23,H-1.6),(0,1,0))[0]
 R=b.ray_cast((X,55,H-1.6),(0,-1,0))[0]
 return H,(L.y+R.y)/2 if L and R else 43
heights,centers=np.array([section(X) for X in stations]).T
H=np.interp(x,stations,heights)
mid=np.interp(x,stations,centers)
d=H-z
# Define the crown directly in plan. Reparameterize each shoulder
# section around its 1.6 mm chord, retaining a rounded rim.
line=30.15+.196*(x-45)
u=s-mid
theta=np.arctan2(u,np.maximum(1.6-d,0))
depth=1.6*(1-np.cos(theta))+np.maximum(d-1.6,0)
width=1.55+.047*(depth-1.6)
Y=line-.135*depth+width*np.sin(theta)
Z=H-depth
# Keep the return at the underside of the pointed end rounded.
end=ease((x-102)/9)
edge=ease((d-.35)/np.maximum(.6,8-.77*(x-102)))
fade=1-end*edge
fade*=1-ease((x-105)/4)
w=ease((x-33)/12)*ease((s-24)/3)*ease((48-s)/3)*ease((z-28)/6)
w*=ease((np.hypot(x-66.875,z-15.125)-20)/3)
w*=1-ease((d-2.3)/np.interp(x,[45,60,76,95,110],[4,5,9,13,5]))
v=a.copy()
v[:,1]+=np.sign(y)*w*(fade*(Y-s)+(1-fade)*(.315+.058*(x-108)))
v[:,2]+=w*fade*(Z-z)
put(body,v)
bpy.context.view_layer.update()
coverage('V61')
render('newtop',(69,0,300),(69,0,0),116,(1400,1250))
views('new')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V61-study.blend'),compress=True)
