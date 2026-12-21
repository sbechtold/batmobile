import bpy,numpy as np
from mathutils.bvhtree import BVHTree
o=bpy.data.objects['Circle_Circle.002']
m=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
m.calc_loop_triangles()
t=np.array([f.vertices[:] for f in m.loop_triangles])
v=np.array([p.co[:] for p in m.vertices])
t=t[(v[t,0]+1.5*v[t,2]).max(1)>137.499]
tree=BVHTree.FromPolygons(v,t,all_triangles=True)
pairs=[(i,j) for i,j in tree.overlap(tree) if i<j and not set(t[i]).intersection(t[j])]
print("CHECK nonadjacent fin triangle intersections",len(pairs))
if pairs:
 a=v[t[[p[0] for p in pairs]]].mean(1)
 print(a.min(0),a.max(0),a[:4])
assert not pairs
from pathlib import Path
with bpy.data.libraries.load(str(Path('build/m55/Batmobile-V55-study.blend').resolve())) as (src,dst):
 dst.objects=[o.name]
old=dst.objects[0]
def read(k):
 a=np.empty(3*len(k.data),'f')
 k.data.foreach_get('co',a)
 return a.reshape(-1,3)
a,b=map(read,old.data.shape_keys.key_blocks)
c,d=map(read,o.data.shape_keys.key_blocks)
assert np.array_equal(a,c)
print('CHECK identical bare mesh vertices',len(a))
q=a[np.any(b!=d,axis=1)]
print('CHECK minimum x + 1.5z of edited vertices',min(q[:,0]+1.5*q[:,2]))
assert min(q[:,0]+1.5*q[:,2])>137.5
