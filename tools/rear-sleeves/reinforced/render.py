import bpy as b,mathutils as mu
from pathlib import Path
d=Path(__file__).resolve().parent
b.ops.wm.read_factory_settings(use_empty=True);s=b.context.scene
s.world=b.data.worlds.new('Studio');s.world.color=(.42,.45,.5)
s.render.engine='CYCLES';s.cycles.samples=14;s.cycles.use_denoising=False
s.render.resolution_x=1800;s.render.resolution_y=950;s.render.resolution_percentage=100;s.render.film_transparent=True
for file,x,c in [('Reference-A',-8.6,(.32,.4,.49,1)),('Sleeve-B-5.95',8.6,(.016,.46,.39,1))]:
 b.ops.wm.stl_import(filepath=str(d/'out'/(file+'.stl')))
 o=b.context.object
 b.ops.object.origin_set(type='ORIGIN_GEOMETRY',center='BOUNDS');o.location=(x,0,0)
 o.rotation_euler.z=3.14159
 m=b.data.materials.new(file);m.diffuse_color=c;m.roughness=.38;o.data.materials.append(m)
for v,e,w in [((-18,-25,33),17500,17),((24,-20,9),8000,16),((9,24,20),12000,14)]:
 b.ops.object.light_add(type='AREA',location=v);l=b.context.object;l.data.energy=e;l.data.size=w;l.rotation_euler=(-l.location).to_track_quat('-Z','Y').to_euler()
b.ops.object.camera_add(location=(2,-54,31));cam=b.context.object;s.camera=cam;cam.rotation_euler=(-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=40
s.render.filepath=str(d/'render.png');b.ops.render.render(write_still=True)
