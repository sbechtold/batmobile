import bpy,numpy as np
from mathutils.bvhtree import BVHTree
def tree(n):
 return BVHTree.FromObject(bpy.data.objects[n],bpy.context.evaluated_depsgraph_get())
body=tree('Circle_Circle.002')
Z=np.arange(29,49,.25)
X=np.array([max(p.x for y in np.arange(33,46,.05) if (p:=body.ray_cast((125,y,z),(-1,0,0))[0])) for z in Z])
print('CHECK',bpy.path.basename(bpy.data.filepath),'max side offset from best straight line Z29-48.75 mm',round(max(abs(X-np.polyval(np.polyfit(Z,X,1),Z))),4))
panels=[tree(n) for n in ['V48 intake through rear arch','Circle.004_Circle.012','Circle.012_Circle.013']]
def h(x,y):
 return max(p.z for b in panels if (p:=b.ray_cast((x,y,65),(0,0,-1))[0]))
print('CHECK center heights X40-94 step 2',np.round([h(x,0) for x in range(40,95,2)],4).tolist())
for y in (17,19,21):
 heights=np.array([h(x,y) for x in np.arange(58,93,.5)])
 print('CHECK Y',y,'RMS second difference mm over 0.5 mm samples',round(np.mean(np.diff(heights,2)**2)**.5,5))
