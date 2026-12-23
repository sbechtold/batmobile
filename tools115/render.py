import bpy,mathutils as mu
from pathlib import Path
D=Path('out').resolve()
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='CYCLES';s.cycles.samples=16;s.cycles.use_denoising=False;s.render.resolution_percentage=100;s.render.resolution_x=1100;s.render.resolution_y=950
s.world=bpy.data.worlds.new('studio');s.world.color=(.085,.10,.14)
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.clip_end=2000
for loc,power,w in [((4,-48,-55),41000,42),((102,50,-36),17500,35),((65,-35,12),8500,25)]:
 bpy.ops.object.light_add(type='AREA',location=loc);l=bpy.context.object;l.data.energy=power;l.data.shape='DISK';l.data.size=w;l.rotation_euler=(mu.Vector((50,0,10))-l.location).to_track_quat('-Z','Y').to_euler()
for n in [109,115]:
 bpy.ops.wm.stl_import(filepath=str(D/('V%d-shell.stl'%n)))
 o=bpy.context.object
 m=bpy.data.materials.new('mat');m.diffuse_color=(.44,.57,.69,1);o.data.materials.append(m);m.use_nodes=True;nt=m.node_tree;ao=nt.nodes.new('ShaderNodeAmbientOcclusion');ao.samples=4;ao.inputs['Distance'].default_value=16;ao.inputs['Color'].default_value=(.31,.48,.63,1);nt.links.new(ao.outputs[0],nt.nodes.get('Principled BSDF').inputs['Base Color'])
 cam.data.ortho_scale=105;v=mu.Vector((-.39,.18,-1));cam.location=mu.Vector((52,0,10))+150*v;cam.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(D/('under%d.png'%n));bpy.ops.render.render(write_still=True)
 o.hide_render=True
