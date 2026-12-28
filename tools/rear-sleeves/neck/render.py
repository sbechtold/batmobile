import bpy as b,mathutils as mu
from pathlib import Path
P=Path(__file__).resolve().parent
b.ops.wm.read_factory_settings(use_empty=True);s=b.context.scene
s.world=b.data.worlds.new('Studio');s.world.color=(.46,.52,.57)
s.render.engine='CYCLES';s.cycles.samples=12;s.cycles.use_denoising=False
s.render.resolution_x=1700;s.render.resolution_y=640;s.render.resolution_percentage=100;s.render.film_transparent=True
ob={}
for file,c in [('sleeve',(.009,.45,.35)),('shaft',(.18,.27,.37)),('screw',(.96,.31,.025)),('bearing',(.52,.64,.79))]:
 b.ops.wm.stl_import(filepath=str(P/'out'/(file+'-view.stl')))
 o=b.context.object;ob[file]=o
 m=b.data.materials.new(file);m.diffuse_color=(*c,1);m.roughness=.38;m.metallic=.4 if file in ['screw','bearing'] else .03;o.data.materials.append(m)
ctr=mu.Vector((0,21.5,0))
for v,e,w in [((-25,-25,33),18500,17),((24,-20,9),8000,16),((9,24,20),12000,14)]:
 b.ops.object.light_add(type='AREA',location=mu.Vector(v)+ctr);l=b.context.object;l.data.energy=e;l.data.size=w;l.rotation_euler=(ctr-l.location).to_track_quat('-Z','Y').to_euler()
b.ops.object.camera_add(location=(38,33,45));cam=b.context.object;s.camera=cam;cam.rotation_euler=(ctr-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=31
for i in [0,1]:
 if i:
  for k in ['shaft','screw','bearing']:ob[k].hide_render=True
  cam.location=(40,-2,37);cam.rotation_euler=(mu.Vector((0,23.3,0))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=25
 s.render.filepath=str(P/('render%d.png'%i));b.ops.render.render(write_still=True)
