import bpy,numpy as np
from mathutils.bvhtree import BVHTree
o=bpy.data.objects['Circle_Circle.002']
m=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
m.calc_loop_triangles()
t=np.array([f.vertices[:] for f in m.loop_triangles])
v=np.array([p.co[:] for p in m.vertices])
t=t[(v[t,0]+1.5*v[t,2]).max(1)>116]
tree=BVHTree.FromPolygons(v,t,all_triangles=True)
pairs=[(i,j) for i,j in tree.overlap(tree) if i<j and not set(t[i]).intersection(t[j])]
print("CHECK nonadjacent fin triangle intersections",len(pairs))
if pairs:
 a=v[t[[p[0] for p in pairs]]].mean(1)
 print(a.min(0),a.max(0),a[:4])
assert not pairs
from pathlib import Path
assert not o.data.shape_keys
with bpy.data.libraries.load(str(Path('build/m57/Batmobile-V57-study.blend').resolve())) as (src,dst):
 dst.objects=[o.name]
a=np.array([p.co[:] for p in dst.objects[0].data.vertices])
x,y,z=a.T
changed=np.any(v!=a,axis=1)
assert not changed[(x<=55)|(x+1.5*z<=119)|(abs(y)<=25)|(abs(y)>=47)|(z<=27)|(np.hypot(x-66.875,z-15.125)<=20)].any()
print('CHECK protected vertices',len(v)-changed.sum())
