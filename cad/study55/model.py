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
  assert not gaps
  print("CHECK",label,name,'outer',round(outer,3),'stations missing 0.25 mm cover',len(gaps))
import bmesh
from math import pi
bm=bmesh.new()
bm.from_mesh(body.data)
D=137.5
cut=bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),plane_co=(D,0,0),plane_no=(1,0,1.5),dist=.00001,clear_outer=True)
edges=[e for e in cut['geom_cut'] if isinstance(e,bmesh.types.BMEdge) and e.is_valid]
N=152
rows=[]
def face(*vs):
 f=bm.faces.new(vs)
 f.smooth=True
def section(ring):
 # Follow the root from the bottom to the crown along each face.
 p=np.array([tuple(a.co) for a in ring])
 d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p[:,1:],axis=0),axis=1))]
 return d/d[-1],p
def build(sign):
 pool=[e for e in edges if e.verts[0].co.y*sign>0]
 a=min({v for e in pool for v in e.verts},key=lambda v:np.hypot(v.co.z-22.49,abs(v.co.y)-34))
 ring=[a]
 while pool:
  e=next(e for e in a.link_edges if e in pool)
  pool.remove(e)
  a=e.other_vert(a)
  ring.append(a)
 assert a==ring[0]
 k=min(range(len(ring)),key=lambda i:np.hypot(ring[i].co.z-47,abs(ring[i].co.y)-32.6))
 halves=[ring[:k+1],ring[k:][::-1]]
 if abs(halves[0][len(halves[0])//2].co.y)>34: halves.reverse()
 H=[section(q) for q in halves]
 t=np.linspace(0,1,N+1)
 ids=np.r_[0:N+1,N-1:0:-1]
 h=t[ids]
 side=np.sign(np.arange(2*N)-N)
 side[0]=0
 root=np.vstack([np.stack([np.interp(t,d,q) for q in p.T],1)[::1 if j==0 else -1][:-1] for j,(d,p) in enumerate(H)])
 last=None
 for i in range(1,109):
  u=min(1,i/96)
  phi=max(0,i-96)*pi/24
  blend=ease(u/.43)
  z0=22.5+24.5*h
  z=(1-blend)*root[:,2]+blend*z0+5.1*h**2*(1-(1-u)**2)
  start=D-1.5*((1-blend)*root[:,2]+blend*z0)
  x=start*(1-u)+(105.4+10.2*h-1.1*np.sin(pi*h))*u
  center=32.9+(2.8+5.6*h)*u**1.29
  width=(3.2-.95*h)*np.maximum(0,1-(2*h-1)**12)**.5
  x+=width*np.sin(phi)
  center+=.18*width*np.sin(phi)
  y=(1-blend)*abs(root[:,1])+blend*(center+side*width*np.cos(phi))
  # Each triangular band continues from one face around the rounded end.
  # Interpolate one connected surface between bare and ribbed states.
  arc=2.25*np.sin(pi*u)**2-1.42*side*np.cos(phi)*ease((u-.3)/.7)+.65*np.sin(phi)**2
  ribs=0
  for level in [27.7,34.65,41.65,48.8]:
   dist=z-level-arc+1.25*(1-u)**2
   ribs+=np.maximum(0,1-np.sqrt(dist**2+.045)/2.15)
  ribs*=ease(u/.62)*ease((z-23)/4)*ease((51.4-z)/3.1)
  bare=np.stack([x,sign*y,z],1)
  final=bare+np.stack([2.15*ribs*np.sin(phi),sign*side*2.75*ribs*np.cos(phi),0*ribs],1)
  if i==108:
   row=[bm.verts.new(q) for q in bare[:N+1]]
   row+=row[-2:0:-1]
  else: row=[bm.verts.new(q) for q in bare]
  rows.append((row,bare,final))
  if last is not None:
   for j in range(2*N):face(last[j-1],last[j],row[j],row[j-1])
  else:
   for q,(d,_),rr in zip(halves,H,[row[:N+1],[row[0]]+row[:N-1:-1]]):
    j=l=0
    while j<len(q)-1 or l<N:
     if l==N or (j<len(q)-1 and d[j+1]<t[l+1]):
      face(q[j],q[j+1],rr[l]);j+=1
     else:
      face(q[j],rr[l],rr[l+1]);l+=1
  last=row
for sign in [-1,1]:build(sign)
bm.verts.index_update()
new={p for row,_,_ in rows for p in row}
assert all(e.is_manifold for v in new for e in v.link_edges)
fs=list({f for v in new for f in v.link_faces})
bmesh.ops.recalc_face_normals(bm,faces=fs)
if not edges[0].is_contiguous:
 for f in fs:f.normal_flip()
for sign in [-1,1]:
 if not next(e for e in edges if e.verts[0].co.y*sign>0).is_contiguous:
  for f in fs:
   if f.verts[0].co.y*sign>0:f.normal_flip()
assert all(e.is_contiguous for e in edges)
indices=np.array([v.index for row,_,_ in rows for v in row])
target=np.vstack([a for _,_,a in rows])
bm.to_mesh(body.data)
bm.free()
body.data.update()
bpy.context.view_layer.update()
render('bare',(300,0,36),(77,0,26),108,(1400,780))
render('block',(225,-119,87),(83,0,26),115,(1400,850))
body.shape_key_add(name='Continuous fin')
key=body.shape_key_add(name='Triangular rib wrap')
v=coords(body)
v[indices]=target
key.data.foreach_set('co',v.ravel())
key.value=1
bpy.context.view_layer.update()
coverage('V55')
views('new')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V55-study.blend'),compress=True)
