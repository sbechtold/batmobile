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
# Split long triangles inside the trough before fairing. No global remesh.
import bmesh
bm=bmesh.new()
bm.from_mesh(body.data)
for _ in range(5):
 edges=[]
 for edge in bm.edges:
  if edge.calc_length()<1.25:continue
  cx,cy,cz=(edge.verts[0].co+edge.verts[1].co)*.5
  if 49<cx<100 and 20<cy<33 and 14<cz<41:edges.append(edge)
 if not edges:break
 bmesh.ops.subdivide_edges(bm,edges=edges,cuts=1,use_grid_fill=True)
 faces=[f for f in bm.faces if len(f.verts)>3 and 45<f.calc_center_median().x<103 and 19<f.calc_center_median().y<35]
 if faces:bmesh.ops.triangulate(bm,faces=faces)
bm.to_mesh(body.data)
bm.free()
body.data.update()
bpy.context.view_layer.update()
a=coords(body)
x,y,z=a.astype(float).T
from scipy.ndimage import gaussian_filter,map_coordinates
from scipy.interpolate import PchipInterpolator
# Trace the rear envelope in side elevation. Extend the upper point
# down to the fender on a single rake, easing into the lamp housing.
zz=np.arange(20,55,2)
edge=PchipInterpolator(zz,[102.57,102.05,101.76,101.52,101.33,101.23,101.26,101.40,101.61,101.98,102.58,103.32,104.04,104.72,105.55,106.83,109.20,112.16])
e=edge(np.clip(z,20,54))
weight=ease((z-19)/10)*ease((x-e+18)/17)*ease((y-26)/7)*ease((48-y)/5)
# Ease the last 5 mm into the existing point without folding the tip.
pull=PchipInterpolator([20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,49,50,51,52,52.6,53,53.35],
 [-2.3,-1.1,-.16,.78,1.67,2.46,3.13,3.69,4.18,4.51,4.61,4.56,4.54,4.54,4.43,4.22,3.78,3.14,2.10,1.23,.46,0])
weight*=np.maximum(ease((np.hypot(x-66.875,z-15.125)-20)/3),ease((30-y)/2))
dx=pull(np.clip(z,20,53.35))*weight
v=a.astype(float)
v[:,0]+=dx
v[:,1]+=.196*dx
put(body,v)
bpy.context.view_layer.update()
# Ray depth along the aft-facing normal. Keep the slotted insert separate.
objs=[bpy.data.objects[n] for n in ['V48 intake through rear arch','Circle.004_Circle.012','Circle_Circle.002','Circle.012_Circle.013']]
trees=[BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get()) for o in objs]
def height(u,y):
 return max([p.z for b in trees if (p:=b.ray_cast((u+39,y,65),(-.6,0,-1))[0])] or [0])
U=np.arange(10,102.01,.25)
Y=np.arange(-32,32.01,.25)
H=np.array([[height(u,j) for j in Y] for u in U])
# Smooth across panel boundaries. Ignore recessed louvers, glass and wheel cuts.
X=U[:,None]+.6*H
W=(H>12.).astype(float)
W[(abs(Y)<16)&(X>68)&(X<83.5)]=0
W[:,abs(Y)>26.5]=0
def blur(t):return gaussian_filter(t,(12,11))
G=blur(W*H)/np.maximum(blur(W),.0001)
def sample(t,u,y):
 return map_coordinates(t,[(u-U[0])*4,(y-Y[0])*4],order=1,mode='nearest')
for o in objs[:3]:
 v=coords(o).astype(float)
 x,y,z=v.T
 u=x-.6*z
 h=sample(H,u,y)
 target=sample(G,u,y)
 w=ease((x-48)/11)*ease((99-x)/6)*ease((27-abs(y))/3.8)*ease((abs(y)-3)/9)
 w*=ease((z-12)/5)*ease((z-h+3)/2.6)*ease((h-12)/6)
 # Preserve the register all around the two louver banks.
 w*=1-ease((x-63)/5)*ease((88-x)/5)*ease((20-abs(y))/4)
 d=w*1.1*np.tanh((target-h)/1.1)
 v[:,0]+=.6*d
 v[:,2]+=d
 put(o,v)
 print('CHECK deck',o.name,'max correction',abs(d).max())
bpy.context.view_layer.update()
# Fair the steep inside walls in a frame that sees both the valley
# floor and the fin face. Each ray runs outward and down at 45 degrees.
B=BVHTree.FromObject(body,bpy.context.evaluated_depsgraph_get())
def hit(x,s):
 p=B.ray_cast((x,5,s-5),(0,1,-1))[0]
 # Extrapolate the deck tangent outside its panel boundary so hidden
 # interior intersections cannot pull the filtered channel downward.
 base=51.55-.36*x
 plane=base-.14*(s-base-23)/.86
 if not p:return plane
 return plane+float(ease((s-base-23)/2))*(p.z-plane)
grid=np.array([[hit(i,j) for j in np.arange(34,87,.25)] for i in np.arange(37,106,.25)])
fair=gaussian_filter(grid,(19,18))
v=coords(body).astype(float)
x,y,z=v.T
q=np.array([(x-37)*4,(y+z-34)*4])
h=map_coordinates(grid,q,order=1,mode='nearest')
f=map_coordinates(fair,q,order=1,mode='nearest')
w=ease((x-40)/13)*ease((101-x)/10)*ease((y-22.65)/3.8)*ease((35-y)/4)
w*=ease((z-15)/6)*ease((43-z)/7)*np.maximum(ease((np.hypot(x-66.875,z-15.125)-20)/3),ease((30-y)/2))
w*=ease((4-abs(z-h))/2)*ease((y+z-39)/5)
w*=ease((30.15+.196*(x-45)-y-2.1)/2.1)
d=w*3.5*np.tanh((f-z)/3.5)
v[:,1]-=d
v[:,2]+=d
put(body,v)
print('CHECK valley max correction',abs(d).max())
# Retain existing detail normals outside the modified area.
for o in objs[:3]:
 m=o.data
 if not m.has_custom_normals:continue
 ids=np.empty(len(m.loops),np.int32)
 m.loops.foreach_get("vertex_index",ids)
 old=np.empty((len(ids),3),np.float32)
 m.corner_normals.foreach_get("vector",old.ravel())
 new=np.empty((len(m.vertices),3),np.float32)
 m.vertices.foreach_get("normal",new.ravel())
 x,y,z=coords(o).T
 w=ease((x-45)/12)*ease((102-x)/8)*ease((z-14)/6)*ease((45-z)/6)*ease((35-y)/5)*ease((y-5)/8)
 m.normals_split_custom_set((old+(new[ids]-old)*w[ids,None]).tolist())
bpy.context.view_layer.update()
# Area-weighted normals in physical space across irregular triangulation.
# Exclude the vent insert and keep the crisp perimeter of the exhaust.
from scipy.spatial import cKDTree
for o in objs[:3]:
 m=o.data
 pts=coords(o)
 x,y,z=pts.T
 mask=ease((x-43)/12)*ease((102-x)/7)*ease((z-13)/6)*ease((44-z)/6)*ease((36-y)/5)*ease((y-12)/6)
 mask*=ease((30.15+.196*(x-45)-y-1)/3)
 ix=np.where(mask>0)[0]
 m.calc_loop_triangles()
 tri=np.array([p.vertices[:] for p in m.loop_triangles])
 a,b,c=pts[tri].transpose(1,0,2)
 area=np.cross(b-a,c-a)
 field=np.zeros_like(pts)
 for k in range(3):np.add.at(field,tri[:,k],area)
 normals=np.empty_like(pts)
 m.vertices.foreach_get('normal',normals.ravel())
 tree=cKDTree(pts)
 for group in np.array_split(ix,32):
  if not len(group):continue
  for i,js in zip(group,tree.query_ball_point(pts[group],5.5)):
   r=pts[js]-pts[i]
   weight=np.exp(-(r*r).sum(1)/6)*np.maximum(0,normals[js]@normals[i])
   avg=weight@field[js]
   if np.linalg.norm(avg)>1e-7: normals[i]=avg/np.linalg.norm(avg)
 ids=np.empty(len(m.loops),np.int32)
 m.loops.foreach_get("vertex_index",ids)
 old=np.empty((len(ids),3),np.float32)
 m.corner_normals.foreach_get("vector",old.ravel())
 m.normals_split_custom_set((old+(normals[ids]-old)*mask[ids,None]).tolist())
coverage('V67')
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V67-study.blend'),compress=True)
