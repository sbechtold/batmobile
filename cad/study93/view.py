import bpy
from pathlib import Path
from mathutils import Vector
s=bpy.context.scene
D=Path('build/m93').resolve()
v91=next(o for o in s.objects if o.name.startswith('Batmobile'))
hardware=[o for o in s.objects if o.type=='MESH' and o!=v91]
assert len(hardware)==56
transforms=[o.matrix_world.copy() for o in hardware]
bpy.ops.wm.stl_import(filepath=str(D/'Batmobile-V93-height-study.stl'))
v93=bpy.context.object
v93.location.z=3
v93.data.materials.append(v91.data.materials[0])
v93.data.set_sharp_from_angle(angle=.67)
for f in v93.data.polygons:f.use_smooth=True
s.camera.data.type='ORTHO'
s.display.render_aa='8'
s.display.shading.show_object_outline=False
s.render.resolution_x=1800
for model,title in [(v91,'V91'),(v93,'V93')]:
 v91.hide_render=model!=v91
 v93.hide_render=model!=v93
 for name,vec,center,span,h in [('profile',(0,-350,0),(0,0,32),242,570),('quarter',(-211,-319,123),(0,0,30),251,1070),('hood',(-62,-125,74),(-30,0,31),111,870)]:
  s.camera.location=Vector(center)+Vector(vec)
  s.camera.rotation_euler=(-Vector(vec)).to_track_quat('-Z','Y').to_euler()
  s.camera.data.ortho_scale=span
  s.render.resolution_y=h
  s.render.filepath=str(D/(title+'-'+name+'.png'))
  bpy.ops.render.render(write_still=True)
assert all(o.matrix_world==t for o,t in zip(hardware,transforms))
print('All 56 hardware transforms fixed')
