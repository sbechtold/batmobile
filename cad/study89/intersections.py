import bpy,numpy as np
from mathutils.bvhtree import BVHTree
for ver,path in [('V89','m89')]:
 bpy.ops.wm.stl_import(filepath=f'build/{path}/Batmobile-{ver}-exterior-proof.stl')
 m=bpy.context.object.data
 v=np.empty(len(m.vertices)*3,'f')
 m.vertices.foreach_get('co',v)
 v=v.reshape(-1,3)
 f=np.empty(len(m.loops),'i')
 m.loops.foreach_get('vertex_index',f)
 f=f.reshape(-1,3)
 x,y,z=v.T
 mask=np.ones(len(v),bool)
 f=f[mask[f].any(axis=1)]
 t=BVHTree.FromPolygons(v,f,all_triangles=True)
 hits=[(a,b) for a,b in t.overlap(t) if a<b and set(f[a]).isdisjoint(f[b])]
 print(ver,'nonadjacent triangle intersections on complete mesh',len(hits))
 if hits:
  print(v[f[np.array(hits)[:,0]]].mean(axis=1)[::max(1,len(hits)//25)])
 assert not hits
