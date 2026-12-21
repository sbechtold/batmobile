import sys,bpy,numpy as np
from pathlib import Path
from mathutils.bvhtree import BVHTree
P=Path(sys.argv[-1]).resolve()
sc=bpy.context.scene
cam=sc.camera
from mathutils import Vector
def render(n,loc,tgt,scale,res):
 cam.location=loc
 cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler()
 cam.data.ortho_scale=scale
 sc.render.resolution_x,sc.render.resolution_y=res
 sc.render.filepath=str(P/(n+'.png'))
 bpy.ops.render.render(write_still=True)
render('stern',(300,0,26),(77,0,26),118,(1400,730))
render('quarter',(244,-159,111),(74,0,25),151,(1400,850))
render('profile',(67,-300,26),(67,0,26),127,(1400,690))
