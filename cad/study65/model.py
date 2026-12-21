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
from scipy.ndimage import gaussian_filter1d
# Hold the plan guide. Gradually narrow a broad, shallow shoulder
# into the round blade edge. Leave the entire point untouched.
b=BVHTree.FromObject(body,bpy.context.evaluated_depsgraph_get())
xs=np.arange(26,92,.25)
def height(X):
 C=30.15+.196*(X-45)
 return max(p.z for Y in np.arange(C-2,C+2,.1) if (p:=b.ray_cast((X,Y,65),(0,0,-1))[0]))
H=np.interp(x,xs,gaussian_filter1d([height(X) for X in xs],4))
d=H-z
C=30.15+.196*(x-45)
lateral=y-C+.135*d
length=ease((x-32)/15)*(1-ease((x-37)/48))
weight=length*ease((9-d)/7.7)*ease((7-abs(lateral))/5.2)
weight*=ease((np.hypot(x-66.875,z-15.125)-20)/3)
# Feather over the prior shoulder repair before broadening the crest.
weight*=1-(1-ease((x-41)/18))*ease((y-z+9.5)/3.8)
v=a.copy()
v[:,1]+=.40*weight*lateral
v[:,2]+=.22*weight*np.maximum(0,d)
# Ease minor irregularities in the old crown into an elliptical section.
k=ease((x-39)/8)*ease((79-x)/12)*ease((1.3-d)/.7)*ease((1.55-abs(lateral))/.5)
ell=1.6*(1-np.sqrt(np.maximum(.001,1-(lateral/1.48)**2)))
v[:,2]+=k*(d-ell)*(1-.22*weight)
assert np.array_equal(v[(x>=85)|(x<=31)],a[(x>=85)|(x<=31)])
print('CHECK master vertices changed',np.any(v!=a,axis=1).sum(),'maximum displacement mm',round(np.linalg.norm(v-a,axis=1).max(),3))
put(body,v)
bpy.context.view_layer.update()
coverage('V65')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V65-study.blend'),compress=True)
