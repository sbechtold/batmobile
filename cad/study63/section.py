import bpy
import numpy as np
from mathutils.bvhtree import BVHTree
shell=bpy.data.objects['Circle_Circle.002']
b=BVHTree.FromObject(shell,bpy.context.evaluated_depsgraph_get())
def height(x,y):
 return b.ray_cast((x,y,65),(0,0,-1))[0].z
for x in range(56,81,4):
 z=[height(x,y) for y in np.arange(38.5,46.01,.25)]
 print('CHECK',bpy.path.basename(bpy.data.filepath),'X',x,'outward rise after local low mm',round(max(z-np.minimum.accumulate(z)),3))
