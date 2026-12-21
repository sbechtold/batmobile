import bpy,numpy as np
from mathutils.bvhtree import BVHTree
b=BVHTree.FromObject(bpy.data.objects['Circle_Circle.002'],bpy.context.evaluated_depsgraph_get())
for q in [-6,-5,-4,-3,-2,0,2]:
 v=np.array([b.ray_cast((x,60,60-q),(0,-1,-1))[0].y for x in np.arange(30,51,.25)])
 print('CHECK',bpy.path.basename(bpy.data.filepath),'section',q,'max inward reversal mm',round(max(np.maximum.accumulate(v)-v),4))
