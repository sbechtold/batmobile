import bpy as b, os
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=14
s.cycles.use_denoising=False
s.render.resolution_x=860
s.render.resolution_y=610
s.world=b.data.worlds.new('Studio')
s.world.color=(.36,.39,.45)
target=Vector((70,0,30))
def point(o):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
for pos,power,size in [((135,-70,155),280000,90),((0,80,110),200000,60),((130,80,35),65000,65)]:
 b.ops.object.light_add(type='AREA',location=pos)
 l=b.context.object;l.data.energy=power;l.data.size=size;point(l)
b.ops.object.camera_add()
c=s.camera=b.context.object;c.data.type='ORTHO'
mat=b.data.materials.new('Graphite');mat.diffuse_color=(.12,.15,.19,1);mat.metallic=.32;mat.roughness=.43
for ver in [125,116]:
 b.ops.wm.stl_import(filepath=os.path.abspath('out/V%d-shell.stl'%ver))
 obj=b.context.object;obj.data.materials.append(mat)
 for name,vec,scale in [('back',(175,0,25),102),('top',(88,-32,119),80)]:
  c.location=target+Vector(vec);point(c);c.data.ortho_scale=scale
  s.render.filepath=os.path.abspath('out/%s%d.png'%(name,ver))
  b.ops.render.render(write_still=True)
 b.data.objects.remove(obj,do_unlink=True)
