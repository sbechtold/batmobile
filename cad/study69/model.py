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
   # Check a vertical line beyond even the widest part of the tread.
   p=t.ray_cast((X,sign*(outer+.25),65),(0,0,-1))[0]
   if p is None or p.z<15.125+np.sqrt(max(0,15.125**2-(X-66.875)**2)): gaps.append(X)
  assert not gaps
  print("CHECK",label,name,'outer',round(outer,3),'stations missing 0.25 mm cover',len(gaps))
from scipy.interpolate import RectBivariateSpline
# One cubic surface across the panel split and the tall inner face.
# The second parameter follows the sloped floor at the base of the fin.
loft=RectBivariateSpline(
 [42,50,60,71,83,94,102,110],
 [18,20,22,24,27,31,36,42,49,56,63,70],[
 [16,18,19.9,22,25.3,27.7,30.4,33,36,39,42,45],
 [16,18,20.4,23.2,25.55,27.17,28.63,30.95,33.7,36,38,40],
 [16.1,18.3,20.9,23.48,25.78,27.28,28.50,30.12,32.67,35.3,38,41],
 [16,18.56,21.39,23.73,26.05,27.77,28.91,30.03,32.12,34.1,36.3,38.7],
 [16.1,18.91,21.52,23.8,26.28,28.2,29.33,30.43,32.15,33.93,35.67,37.4],
 [16.8,19.16,21.35,23.46,26,28.38,29.84,30.98,32.61,34.41,36.12,37.8],
 [18,20,22,23.8,26.1,28.9,30.9,32.1,33.5,35,36.8,38.5],
 [19,21,23,25,28,31,33,34,35,36.4,38.2,40]])
for name in ['Circle_Circle.002','Circle.004_Circle.012','V48 intake through rear arch']:
 obj=bpy.data.objects[name]
 v=coords(obj).astype(float)
 x,y,z=v.T
 s=y+z-51.55+.36*x
 r=loft.ev(x,s)-y
 c=30.15+.196*(x-45)
 w=ease((x-42)/12)*ease((102-x)/7)*ease((s-18.3)/4.8)*ease((67-s)/10)
 w*=ease((c-y-1.65)/2.3)*ease((y-16.5)/4)*ease((52-z)/6)*ease((z-13)/5)
 w*=ease((2.8-abs(r))/1.8)*np.maximum(ease((np.hypot(x-66.875,z-15.125)-17)/2),ease((31.22-y)/.8))
 # Reduce displacement where the deck curls down toward the exhaust lip.
 w*=1-ease((x-91)/6)*ease((25-s)/5)
 # Keep the rolled-under leading lip of the separate trunk panel fixed.
 if name=="Circle.004_Circle.012":w*=ease((x-64.8)/3.6)
 d=r*w*.96
 print('CHECK',name,'moved',sum(abs(d)>.0001),'max mm',round(max(abs(d))*2**.5,4))
 m=obj.data
 ids=np.empty(len(m.loops),np.int32)
 m.loops.foreach_get('vertex_index',ids)
 old=np.empty((len(ids),3),np.float32)
 m.corner_normals.foreach_get('vector',old.ravel())
 v[:,1]+=d
 v[:,2]-=d
 put(obj,v)
 ds=loft.ev(x,s,dy=1)
 n=np.column_stack([loft.ev(x,s,dx=1)+.36*ds,ds-1,ds])
 n/=np.linalg.norm(n,axis=1)[:,None]
 m.normals_split_custom_set((old+(n[ids]-old)*w[ids,None]).tolist())
bpy.context.view_layer.update()
coverage('V69')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V69-study.blend'),compress=True)
