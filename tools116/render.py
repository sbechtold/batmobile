import bpy,mathutils as mu
from pathlib import Path
D=Path('out').resolve()
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='CYCLES';s.cycles.samples=8;s.cycles.use_denoising=False;s.render.resolution_percentage=100;s.render.resolution_x=820;s.render.resolution_y=525
s.world=bpy.data.worlds.new('studio');s.world.color=(.085,.10,.14)
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.clip_end=2000
for loc,power,w in [((-74,-41,-49),35500,38),((6,32,-52),22000,34),((65,-35,-42),33000,38)]:
 bpy.ops.object.light_add(type='AREA',location=loc);l=bpy.context.object;l.data.energy=power;l.data.shape='DISK';l.data.size=w;l.rotation_euler=(mu.Vector((loc[0]+12,0,11))-l.location).to_track_quat('-Z','Y').to_euler()
for n in [115,116]:
 bpy.ops.wm.stl_import(filepath=str(D/('V%d-shell.stl'%n)))
 o=bpy.context.object
 m=bpy.data.materials.new('mat');m.diffuse_color=(.44,.57,.69,1);o.data.materials.append(m);m.use_nodes=True;nt=m.node_tree;ao=nt.nodes.new('ShaderNodeAmbientOcclusion');ao.samples=4;ao.inputs['Distance'].default_value=16;ao.inputs['Color'].default_value=(.31,.48,.63,1);nt.links.new(ao.outputs[0],nt.nodes.get('Principled BSDF').inputs['Base Color'])
 for tag,point,vec,w in [('front',(-54,16,15),(.35,-.66,-1),47),('cockpit',(1,9,28),(-.19,-.31,-1),54),('rear',(47,20,12),(-.42,-.46,-1),58)]:
  v=mu.Vector(vec);cam.location=mu.Vector(point)+150*v;cam.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=w
  s.render.filepath=str(D/(tag+str(n)+'.png'));bpy.ops.render.render(write_still=True)
 o.hide_render=True
