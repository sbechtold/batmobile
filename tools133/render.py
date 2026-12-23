import bpy as b,os
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=24
s.cycles.use_denoising=False
s.render.resolution_x=900
s.render.resolution_y=540
s.world=b.data.worlds.new('Studio')
s.world.color=(.24,.26,.3)
target=Vector((41,39,24))
def point(o):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
for pos,power,size in [((126,92,125),220000,60),((-32,50,90),240000,34),((15,160,28),84000,52),((130,-60,75),250000,65)]:
 b.ops.object.light_add(type='AREA',location=pos)
 l=b.context.object;l.data.energy=power;l.data.shape='RECTANGLE';l.data.size=size*2;l.data.size_y=size*.45;point(l)
b.ops.object.camera_add()
c=s.camera=b.context.object;c.data.type='ORTHO'
mat=b.data.materials.new('Graphite');mat.diffuse_color=(.14,.16,.2,1);mat.metallic=.62;mat.roughness=.28
import sys
for ver in sys.argv[sys.argv.index('--')+1:]:
 b.ops.wm.stl_import(filepath=os.path.abspath('out/V%s-shell.stl'%ver))
 obj=b.context.object;obj.data.materials.append(mat)
 for name,vec,scale in [('quarter',(80,160,65),58),('side',(0,160,20),65),('flare',(-105,130,120),53)]:
  c.location=target+Vector(vec);point(c);c.data.ortho_scale=scale
  s.render.filepath=os.path.abspath('out/strip%s%s.png'%(name,ver))
  b.ops.render.render(write_still=True)
 b.data.objects.remove(obj,do_unlink=True)
