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
# Compare untouched V54 vertices directly with the reopened V55 scene.
from pathlib import Path
with bpy.data.libraries.load(str(Path('build/m54/Batmobile-V54-study.blend').resolve())) as (src,dst):
 dst.objects=[o.name]
old=dst.objects[0]
coords=np.array([p.co[:] for p in old.data.vertices])
protected=coords[coords[:,0]+1.5*coords[:,2]<137.499]
after=set(map(tuple,v))
assert all(tuple(p) in after for p in protected)
print('CHECK unchanged original vertices forward of fin cut',len(protected))
print('CHECK shape key',o.data.shape_keys.key_blocks[1].name,o.data.shape_keys.key_blocks[1].value)
