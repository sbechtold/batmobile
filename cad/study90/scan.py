import bpy,numpy as np
from mathutils.bvhtree import BVHTree
bpy.ops.wm.stl_import(filepath='build/m89/Batmobile-V89-exterior-proof.stl')
o=bpy.context.object
tree=BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get())
for name,x0,x1,y0,y1 in [('hood',-92,-74,0,19),('deck',60,89,0,20),('shoulder',26,58,12,36)]:
 a=np.zeros(((x1-x0)*5+1,(y1-y0)*5+1))
 for i,j in np.ndindex(a.shape):
  x,y=i/5+x0,j/5+y0
  if name=='shoulder':a[i,j]=tree.ray_cast((x,60,y),(0,-1,0))[0].y
  else:a[i,j]=tree.ray_cast((x,y,65),(0,0,-1))[0].z
 np.save('build/m90/'+name+'.npy',a)
