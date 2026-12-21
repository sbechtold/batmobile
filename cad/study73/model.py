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
from scipy.interpolate import CubicSpline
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
# Move the rim of the opening closer to the tire. Leave the deep barrel unchanged.
w=ease((y-36)/8)*ease((22.6-r)/3.7)*ease((2.15-abs(a))/.76)
cut=2.17-.53*ease((abs(a)-.7)/.75)
s=r-w*cut
# Fair the return above the opening into a sloping shoulder.
slope=CubicSpline([-2,-1.45,-1,-.7,-.4,0,.35,.65,.92,1.2,1.5,2],
 [.011,.012,.026,.065,.111,.153,.117,.072,.046,.031,.021,.015])
def face(s,a):
 return 47.94-.65*ease((abs(a)-.65)/.98)-slope(np.clip(a,-2,2))*(s-17.35)**2
h=face(s,a)
mix=.96*ease((y-41.8)/3.65)*ease((s-16.47)/.78)*ease((23.9-s)/4.0)*ease((1.85-abs(a))/.65)
Y=y+mix*(h-y)
v=np.c_[66.875+s*np.sin(a),Y,15.125+s*np.cos(a)]
put(body,v)
# Normals follow the shaped outer cheek and turn inward around the small rolled edge.
ds=(face(s+.01,a)-face(s-.01,a))/.02
da=(face(s,a+.01)-face(s,a-.01))/.02/np.maximum(s,1)
out=np.c_[-ds*np.sin(a)-da*np.cos(a),np.ones(len(s)),-ds*np.cos(a)+da*np.sin(a)]
def unit(n):return n/np.maximum(np.linalg.norm(n,axis=1)[:,None],1e-9)
lip=ease((s-16.5)/.65)
rad=np.c_[-np.sin(a),np.zeros(len(s)),-np.cos(a)]
N=unit(lip[:,None]*unit(out)+(1-lip[:,None])*rad)
f=np.maximum(mix,ease((y-42)/3.5)*ease((21-s)/2.2)*ease((1.46-abs(a))/.54))
n=unit(old*(1-f[ids,None])+N[ids]*f[ids,None])
m.normals_split_custom_set(n.tolist())
bpy.context.view_layer.update()
coverage('V73')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V73-study.blend'),compress=True)
