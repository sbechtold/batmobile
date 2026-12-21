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
m=body.data
orig=coords(body).astype(float)
ids=np.empty(len(m.loops),np.int32)
m.loops.foreach_get('vertex_index',ids)
old=np.empty((len(ids),3),'f')
m.corner_normals.foreach_get('vector',old.ravel())
def polar(p):
 x,y,z=p.T
 return np.hypot(x-66.875,z-15.125),np.arctan2(x-66.875,z-15.125),y
r,a,y=polar(orig)
def shape(x,y,z):
 u=x-66.875
 w=z-15.125
 r=np.hypot(u,w)
 a=np.arctan2(u,w)
 # Open up the arch at the crown and fair the two lower returns.
 g=np.where(u<0,1.,ease((z-3.65)/1.75))*ease((y-38)/5)*ease((23.8-r)/4.5)
 foot=ease((10-z)/4.1)
 radial=.39+.06*np.cos(2*a)
 delta=g*radial*ease((z-8)/6)
 X=x+np.sin(a)*delta+np.sign(u)*g*(.32*ease((16-z)/5)+foot*(.74-.60*ease((5.55-z)/1.85)-.16*np.tanh(u)))
 Z=z+np.cos(a)*delta
 # Blend the high point on the lip into the outer shoulder.
 cap=ease((y-41)/5)*ease((23.8-r)/4.3)*ease((r-16.36)/.82)*ease((1.75-abs(a))/.87)
 width=47.94-.65*ease((abs(a)-.65)/.98)
 slope=.009+.14*np.exp(-((a-.06)/.59)**2)+.026*ease((a+.1)/.9)
 t=r-17.35
 H=width-slope*t*t+.53*np.exp(-((t-.19)/1.75)**2)
 Y=y+.51*cap*(H-y)
 return np.stack((X,Y,Z),1)
v=shape(*orig.T)
J=np.stack([(shape(*(orig+e).T)-shape(*(orig-e).T))/.002 for e in .001*np.eye(3)],axis=1)
assert np.linalg.det(J).min()>0
print("CHECK minimum sampled Jacobian determinant",np.linalg.det(J).min())
n=np.einsum('ijk,ik->ij',np.linalg.inv(J)[ids],old)
n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-10)
put(body,v)
m.normals_split_custom_set(n.tolist())
bpy.context.view_layer.update()
coverage('V86')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V86-study.blend'),compress=True)
