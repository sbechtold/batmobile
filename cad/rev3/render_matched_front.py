import bpy
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(P/'batmobile-v3-exterior.blend'))
s=bpy.context.scene;cam=s.camera
cam.data.type='PERSP';cam.data.lens=105;cam.location=(-400,0,37)
cam.rotation_euler=(Vector((0,0,24))-cam.location).to_track_quat('-Z','Y').to_euler()
s.render.film_transparent=True
for o in bpy.data.objects:
 if o.name.startswith('Plane'):o.hide_render=True
s.render.resolution_x=1150;s.render.resolution_y=780;s.cycles.samples=36;s.render.filepath=str(P/'front-perspective.png')
bpy.ops.render.render(write_still=True)
