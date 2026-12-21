from pathlib import Path
import bpy,bmesh,numpy as np
from mathutils.bvhtree import BVHTree
dg=bpy.context.evaluated_depsgraph_get()
def tree(o):return BVHTree.FromObject(o,dg)
shell=bpy.data.objects['Circle_Circle.002']
shelltree=tree(shell)
trees=[]
for i in range(1,5):
 o=bpy.data.objects['V74 rib '+str(i) if i<4 else 'V74 rib fillet']
 bm=bmesh.new()
 bm.from_mesh(o.data)
 assert all(e.is_manifold and e.is_contiguous for e in bm.edges)
 assert bm.calc_volume(signed=True)>0
 bm.free()
 m=o.evaluated_get(dg).data
 v=np.array([p.co[:] for p in m.vertices])
 assert {tuple(p) for p in v}=={tuple(p) for p in v*[1,-1,1]}
 m.calc_loop_triangles()
 faces=np.array([f.vertices[:] for f in m.loop_triangles])
 t=BVHTree.FromPolygons(v,faces,all_triangles=True)
 hits=[(a,b) for a,b in t.overlap(t) if a<b and set(faces[a]).isdisjoint(faces[b])]
 print('CHECK',i,'self hits',len(hits),'shell contacts',len(t.overlap(shelltree)),'other rib contacts',[len(t.overlap(b)) for b in trees])
 if hits:print(v[faces[hits[0][0]]])
 assert not hits and t.overlap(shelltree) and all(bool(t.overlap(b))==(i==4) for b in trees)
 assert all(not t.overlap(tree(bpy.data.objects[n])) for n in ('tire','tire.001'))
 trees.append(t)
with bpy.data.libraries.load(str(Path('build/m73/Batmobile-V73-study.blend').resolve())) as (src,dst):
 dst.objects=[shell.name]
for attr,key,kind,count in [('vertices','co','f',3),('loops','vertex_index','i',1),('corner_normals','vector','f',3)]:
 def read(m):
  a=getattr(m,attr)
  v=np.empty(len(a)*count,kind)
  a.foreach_get(key,v)
  return v
 assert np.array_equal(read(shell.data),read(dst.objects[0].data))
 print('CHECK V73 identical',attr)
