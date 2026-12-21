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
# Reconstruct the medial surface from transverse rays. Fit a local plane
# near the perimeter so rolled edges never collapse to zero thickness.
a=coords(body)
x,y,z=a.astype(float).T
s=abs(y)
v=a.copy()
tree=BVHTree.FromObject(body,bpy.context.evaluated_depsgraph_get())
def sample(X,Z):
 p=tree.ray_cast((X,24,Z),(0,1,0))[0]
 q=tree.ray_cast((X,60,Z),(0,-1,0))[0]
 if p and q and 1.6<q.y-p.y<7.2 and p.y>26:
  return [(p.y+q.y)/2,(q.y-p.y)/2]
 return [0,0]
grid=np.array([[sample(i/2,j/2) for j in range(50,120)] for i in range(100,240)])
def fit(X,Z):
 i,j=round(2*X)-100,round(2*Z)-50
 u,d=np.mgrid[i-8:i+9,j-8:j+9]
 h=grid[u,d]
 ok=h[:,:,0]>0
 U=(u[ok]+100)/2-X
 D=(d[ok]+50)/2-Z
 if len(U)<6:return 0,0
 A=np.array([np.ones_like(U),U,D]).T
 B=A.T*np.exp(-.42*(U**2+D**2))
 return np.linalg.solve(B@A+np.diag([0,.025,.025]),B@h[ok])[0]
# The panel flares by a fixed amount per mm of rise and rearward travel.
plane=35.35+.163*(x-80)+.18*(z-42)
root=np.interp(x,[55,70,80,90,100,115],[37,37,34,30,27,27])
w=ease((x-55)/13)*ease((z-root)/9)*ease((s-25)/4)*ease((48-s)/4)
w*=ease((np.hypot(x-66.875,z-15.125)-20)/4)*ease((x+1.5*z-119)/9)
for k in np.flatnonzero(w):
 mid,r=fit(x[k],z[k])
 if mid:
  ratio=(2.22-.044*(z[k]-42))/max(1.55,r)
  target=plane[k]+(s[k]-mid)*np.clip(ratio,.72,1.12)
  v[k,1]+=np.sign(y[k])*w[k]*(target-s[k])
# Fair lateral displacement only, leaving the silhouette and rolled edge intact.
edges=np.empty(2*len(body.data.edges),np.int32)
body.data.edges.foreach_get('vertices',edges)
i,j=edges.reshape(-1,2).T
i,j=np.r_[i,j],np.r_[j,i]
count=np.bincount(i,minlength=len(a)).clip(1)
shift=(v[:,1]-y)
blend=.52*ease(w/.25)
for _ in range(14):
 shift+=blend*(np.bincount(i,weights=shift[j],minlength=len(a))/count-shift)
v[:,1]=y+shift
put(body,v)
bpy.context.view_layer.update()
coverage('V60')
views('new')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V60-study.blend'),compress=True)
