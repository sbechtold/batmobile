import bpy,mathutils as mu
from pathlib import Path
D=Path('out').resolve()
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=12;s.cycles.use_denoising=False;s.render.resolution_percentage=100;s.render.resolution_x=1560;s.render.resolution_y=805
s.world=bpy.data.worlds.new('studio');s.world.color=(.22,.28,.36)
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=68
v=mu.Vector((0,-.9,1));cam.location=mu.Vector((0,0,8))+100*v;cam.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
for loc,power,w in [((-36,-20,53),20400,32),((28,17,50),25100,12),((10,40,0),13400,25)]:
 bpy.ops.object.light_add(type='AREA',location=loc);l=bpy.context.object;l.data.energy=power;l.data.shape='RECTANGLE';l.data.size=w;l.data.size_y=w*.38;l.rotation_euler=(-l.location).to_track_quat('-Z','Y').to_euler()
for x,file in [(-16.3,D/'V117-rim-x4.stl'),(16.3,D/'V118-rim-x4.stl')]:
 for f,c in [(file,(.27,.44,.57)),(Path('release/STL/rear-tire.stl'),(.032,.04,.054)),(D/'demo-screw.stl',(.07,.08,.1))]:
  bpy.ops.wm.stl_import(filepath=str(f.resolve()));o=bpy.context.object;o.location.x=x
  m=bpy.data.materials.new('finish');m.diffuse_color=(*c,1);o.data.materials.append(m)
s.render.filepath=str(D/'V118-rims.png');bpy.ops.render.render(write_still=True)
for o in list(s.objects):
 if o.type=='MESH':
  if 'V118' not in o.name:o.hide_render=True
  else:o.location.x=0
cam.data.ortho_scale=31
v=mu.Vector((0,-1,.62));cam.location=mu.Vector((0,0,9))+100*v;cam.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
s.render.resolution_x=1100;s.render.resolution_y=940
s.render.filepath=str(D/'V118-bowl.png');bpy.ops.render.render(write_still=True)
