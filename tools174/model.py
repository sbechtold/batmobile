import bpy as b, os
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.unit_settings.system='METRIC'
s.unit_settings.scale_length=.001
s.unit_settings.length_unit='MILLIMETERS'
b.ops.wm.stl_import(filepath=os.path.abspath('out/V174-shell.stl'))
o=b.context.object
print(o.dimensions,len(o.data.polygons))
assert len(o.data.polygons)==(os.path.getsize('out/V174-shell.stl')-84)//50
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':
  a.spaces.active.region_3d.view_distance=335
  a.spaces.active.region_3d.view_location=(0,0,22)
  a.spaces.active.overlay.show_floor=False
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('out/V174-shell.blend'),compress=True)
from mathutils.bvhtree import BVHTree
mesh=o.data
tree=BVHTree.FromPolygons([v.co for v in mesh.vertices],[p.vertices[:] for p in mesh.polygons],all_triangles=True)
hits=[(i,j) for i,j in tree.overlap(tree) if i<j and not set(mesh.polygons[i].vertices[:]).intersection(mesh.polygons[j].vertices[:])]
print('Nonadjacent intersections',len(hits),[mesh.polygons[i].center[:] for i,j in hits[:12]])
assert not hits
