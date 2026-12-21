import bpy,sys,numpy as np
from mathutils.bvhtree import BVHTree
from pathlib import Path
trees=[BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get()) for o in bpy.context.scene.objects if o.name in ['Circle.004_Circle.012','Circle_Circle.002','V48 intake through rear arch','V43 windshield roof and scoop']]
X=np.arange(26,123,.24)
Y=np.arange(10,29,.24)
h=np.array([[max([p.z for t in trees if (p:=t.ray_cast((x,y,60),(0,0,-1))[0])]+[0]) for y in Y] for x in X])
np.save(Path(sys.argv[-1])/'deck.npy',h)
