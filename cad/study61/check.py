import bpy,numpy as np
from mathutils.bvhtree import BVHTree
o=bpy.data.objects['Circle_Circle.002']
m=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
m.calc_loop_triangles()
t=np.array([f.vertices[:] for f in m.loop_triangles])
v=np.array([p.co[:] for p in m.vertices])
t=t[(v[t,2].max(1)>27)&(v[t,0].max(1)>32)&(abs(v[t,1]).max(1)>23)]
tree=BVHTree.FromPolygons(v,t,all_triangles=True)
pairs=[(i,j) for i,j in tree.overlap(tree) if i<j and not set(t[i]).intersection(t[j])]
print("CHECK nonadjacent fin triangle intersections",len(pairs))
if pairs:
 a=v[t[[p[0] for p in pairs]]].mean(1)
 print(a.min(0),a.max(0),a[:10])
assert not pairs
from pathlib import Path
assert not o.data.shape_keys
with bpy.data.libraries.load(str(Path('build/m60/Batmobile-V60-study.blend').resolve())) as (src,dst):
 dst.objects=[o.name]
a=np.array([p.co[:] for p in dst.objects[0].data.vertices])
x,y,z=a.T
changed=np.any(v!=a,axis=1)
assert not changed[(x<=33)|(abs(y)<=24)|(abs(y)>=48)|(z<=27)|(np.hypot(x-66.875,z-15.125)<=20)].any()
print('CHECK protected vertices',len(v)-changed.sum())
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
 old=traces(a,sign)
 new=traces(v,sign)
 print('CHECK side',sign,'maximum crown height change',round(max(abs(new[:,0]-old[:,0])),3))
 for label,r in [('V60',old),('V61',new)]:
  edges=r[:241,1:]
  print('CHECK',sign,label,'45 to 105 mm edge deviation from parallel lines',np.round(abs(edges-np.median(edges,axis=0)).max(0),3))
  print('CHECK',sign,label,'center offsets at 105 through 112 mm',np.round(r[240:269:4,1:3].mean(1),3))
 assert np.max(abs(new[:241,1:]-np.median(new[:241,1:],axis=0)))<.1
 center=new[:,1:3].mean(1)
 print('CHECK',sign,'max absolute midpoint offset from parallel guide 45 to 112.5',round(np.max(abs(center+.061)),4))
 assert np.max(abs(center+.061))<.1
 assert np.max(abs(new[:,0]-old[:,0]))<.1
