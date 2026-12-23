import bpy as b,os
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=25
s.cycles.use_denoising=False
s.render.resolution_x=900
s.render.resolution_y=540
s.world=b.data.worlds.new('Studio')
s.world.color=(.24,.26,.3)
target=Vector((65,38,20))
def point(o):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
for pos,power,size in [((126,92,125),220000,60),((-32,50,90),240000,34),((15,160,28),84000,52),((130,-60,75),250000,65)]:
 b.ops.object.light_add(type='AREA',location=pos)
 l=b.context.object;l.data.energy=power;l.data.size=size;point(l)
b.ops.object.camera_add()
c=s.camera=b.context.object;c.data.type='ORTHO'
mat=b.data.materials.new('Graphite');mat.diffuse_color=(.14,.16,.2,1);mat.metallic=.24;mat.roughness=.32
import sys
for ver in sys.argv[sys.argv.index('--')+1:]:
 b.ops.wm.stl_import(filepath=os.path.abspath('out/V%s-shell.stl'%ver))
 obj=b.context.object;obj.data.materials.append(mat)
 for name,vec,scale in [('quarter',(91,150,51),99),('side',(0,160,6),96),('flare',(-107,133,105),85)]:
  c.location=target+Vector(vec);point(c);c.data.ortho_scale=scale
  s.render.filepath=os.path.abspath('out/%s%s.png'%(name,ver))
  b.ops.render.render(write_still=True)
 b.data.objects.remove(obj,do_unlink=True)
