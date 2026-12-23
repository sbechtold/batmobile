import bpy as b, os
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=26
s.cycles.use_denoising=False
s.render.resolution_x=860
s.render.resolution_y=610
s.world=b.data.worlds.new('Studio')
s.world.color=(.11,.12,.14)
target=Vector((80,0,26))
def point(o):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
for pos,power,size in [((90,-105,126),390000,55),((0,80,110),200000,60),((162,60,55),88000,50),((65,82,118),320000,32)]:
 b.ops.object.light_add(type='AREA',location=pos)
 l=b.context.object;l.data.energy=power;l.data.size=size;point(l)
b.ops.object.camera_add()
c=s.camera=b.context.object;c.data.type='ORTHO'
mat=b.data.materials.new('Graphite');mat.diffuse_color=(.10,.12,.15,1);mat.metallic=.32;mat.roughness=.22
for ver in [126,125]:
 b.ops.wm.stl_import(filepath=os.path.abspath('out/V%d-shell.stl'%ver))
 obj=b.context.object;obj.data.materials.append(mat)
 b.ops.object.shade_smooth_by_angle(angle=.55)
 for name,vec,scale in [('back',(175,0,24),95),('top',(138,-22,112),86)]:
  c.location=target+Vector(vec);point(c);c.data.ortho_scale=scale
  s.render.filepath=os.path.abspath('out/%s%d.png'%(name,ver))
  b.ops.render.render(write_still=True)
 b.data.objects.remove(obj,do_unlink=True)
