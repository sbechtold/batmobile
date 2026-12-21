import bpy,sys
from pathlib import Path
from mathutils import Vector
p=Path(sys.argv[-1]).resolve()
sc=bpy.context.scene
mat=bpy.data.objects['V43 windshield roof and scoop'].data.materials[0]
for o in sc.objects:
 if o.type=='MESH':o.hide_render=True
bpy.ops.wm.stl_import(filepath=str(p/'Batmobile-V47-nose.stl'))
o=bpy.context.object
o.data.materials.append(mat)
print('dimensions',o.dimensions)
cam=sc.camera
cam.location=(-130,-138,150)
cam.rotation_euler=(Vector((56,0,18))-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.ortho_scale=156
sc.render.resolution_x,sc.render.resolution_y=1000,800
sc.render.filepath=str(p/'inspect.png')
bpy.ops.render.render(write_still=True)
