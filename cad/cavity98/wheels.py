import bpy,numpy as np
from mathutils.bvhtree import BVHTree
bpy.ops.wm.stl_import(filepath='build/m98/Batmobile-V98-shell.stl')
o=bpy.context.object
tree=BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get())
for x,r,y in [(-72.12,13,26),(66.88,15.125,31)]:
 for sign in [-1,1]:
  gaps=[]
  for u in np.linspace(y-.2,y+16.2,165):
   for angle in np.linspace(-np.pi/2,np.pi*1.5,720,endpoint=False):
    hit=tree.ray_cast((x,sign*u,r-5),(np.cos(angle),0,np.sin(angle)))[3]
    if hit is not None:gaps.append(hit-r)
  print('wheel swept cylinder',x,sign,'radial minimum',min(gaps),flush=True)
  print('top',min(gaps[360::720]))
  assert min(gaps)>.7
