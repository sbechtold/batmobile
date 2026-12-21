import bpy,numpy as np
from mathutils.bvhtree import BVHTree
o=bpy.data.objects['Circle_Circle.002']
m=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
m.calc_loop_triangles()
t=np.array([f.vertices[:] for f in m.loop_triangles])
v=np.array([p.co[:] for p in m.vertices])
t=t[(v[t,2].max(1)>21)&(v[t,0].max(1)>32)&(abs(v[t,1]).max(1)>23)]
tree=BVHTree.FromPolygons(v,t,all_triangles=True)
pairs=[(i,j) for i,j in tree.overlap(tree) if i<j and not set(t[i]).intersection(t[j])]
print("CHECK nonadjacent fin triangle intersections",len(pairs))
if pairs:
 a=v[t[[p[0] for p in pairs]]].mean(1)
 print(a.min(0),a.max(0),a[:10])
assert not pairs
# Check all evaluated vertices in world space, including paired parts.
dg=bpy.context.evaluated_depsgraph_get()
points=[]
for ob in bpy.context.scene.objects:
 if ob.type!='MESH':continue
 mesh=ob.evaluated_get(dg).data
 xyz=np.empty(3*len(mesh.vertices),np.float32)
 mesh.vertices.foreach_get('co',xyz)
 M=np.array(ob.matrix_world)
 points.append(xyz.reshape(-1,3)@M[:3,:3].T+M[:3,3])
allpts=np.vstack(points)
def ordered(p):
 return p[np.lexsort((p[:,1],p[:,2],p[:,0]))]
left=ordered(allpts[allpts[:,1]<0]*[1,-1,1])
right=ordered(allpts[allpts[:,1]>0])
print('CHECK symmetry',len(points),'objects',len(left),len(right),'on plane',len(allpts)-len(left)-len(right))
print('CHECK reflected world max delta',np.max(abs(left-right)))
assert np.array_equal(left,right)
# Intersect both visible edges at two depths below the crown.
def traces(verts,sign):
 b=BVHTree.FromPolygons(verts,t,all_triangles=True)
 rows=[]
 for X in np.arange(45,112.51,.25):
  C=30.15+.196*(X-45)
  h=max(p.z for Y in np.arange(C-4,C+4,.05) if (p:=b.ray_cast((X,sign*Y,65),(0,0,-1))[0]))
  row=[h]
  for drop in [.45,1.0]:
   p=b.ray_cast((X,sign*23,h-drop),(0,sign,0))[0]
   q=b.ray_cast((X,sign*52,h-drop),(0,-sign,0))[0]
   row.extend([sign*p.y-C,sign*q.y-C] if p and q else [np.nan,np.nan])
  rows.append(row)
 return np.array(rows)
for sign in [-1,1]:
 new=traces(v,sign)
 center=new[:,1:3].mean(1)
 print('CHECK max crown center error mm',round(max(abs(center+.061)),4))
 print('CHECK width at 0.45 mm depth X45:85 step 5',np.round((new[:,2]-new[:,1])[:161:20],3))
from pathlib import Path
with bpy.data.libraries.load(str(Path('build/m71/Batmobile-V71-study.blend').resolve())) as (src,dst):
 dst.objects=[o.name]
a=np.array([p.co[:] for p in dst.objects[0].data.vertices])
original=np.array([p.co[:] for p in o.data.vertices])
x,y,z=a.T
fixed=(x<46)|(x>88)|(y<=32.6)|(np.hypot(x-66.875,z-15.125)>=20.7)|(z<=19)
from scipy.spatial import cKDTree
assert cKDTree(original).query(a[fixed])[0].max()==0
print('CHECK fin and shoulder protection verified',sum(fixed))
assert max(abs(center+.061))<.1
# Compare the protected surface in both directions, including triangle connectivity.
def protected(mesh):
 mesh.calc_loop_triangles()
 xyz=np.array([v.co[:] for v in mesh.vertices])
 tris=np.array([f.vertices[:] for f in mesh.loop_triangles])
 x,y,z=xyz.T
 keep=(z>=36)|(np.hypot(x-66.875,z-15.125)>=22)|(y<29)
 return {tuple(sorted(map(tuple,xyz[tri]))) for tri in tris[keep[tris].all(axis=1)]}
before=protected(dst.objects[0].data)
after=protected(o.data)
print("CHECK protected triangles",len(before),"symmetric difference",len(before^after))
assert before==after
