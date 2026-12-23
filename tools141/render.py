import bpy as b,os
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=22
s.cycles.use_denoising=False
s.render.resolution_x=900
s.render.resolution_y=540
s.world=b.data.worlds.new('Studio')
s.world.color=(.24,.26,.3)
target=Vector((54,45,16))
def point(o):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
for pos,power,size in [((126,92,125),220000,60),((-32,50,90),240000,34),((15,160,28),84000,52),((110,-55,105),340000,72)]:
 b.ops.object.light_add(type='AREA',location=pos)
 l=b.context.object;l.data.energy=power;l.data.shape='RECTANGLE';l.data.size=size*2;l.data.size_y=size*.45;point(l)
b.ops.object.camera_add()
c=s.camera=b.context.object;c.data.type='ORTHO'
mat=b.data.materials.new('Graphite');mat.diffuse_color=(.115,.12,.14,1);mat.metallic=.48;mat.roughness=.29
import sys
for ver in sys.argv[sys.argv.index('--')+1:]:
 b.ops.wm.stl_import(filepath=os.path.abspath('out/V%s-shell.stl'%ver))
 obj=b.context.object;obj.data.materials.append(mat)
 for name,vec,scale in [('quarter',(126,160,72),80),('corner',(49,155,35),58),('side',(0,160,2),72),('flare',(4,150,102),76)]:
  target.z=16 if name=="quarter" else (18 if name=="corner" else 21)
  target.x=dict(quarter=67,corner=85,side=66.875,flare=62)[name]
  c.location=target+Vector(vec);point(c);c.data.ortho_scale=scale
  s.render.filepath=os.path.abspath('out/fair%s%s.png'%(name,ver))
  b.ops.render.render(write_still=True)
 target.x=67;target.z=16
 for lamp in [o for o in s.objects if o.type=='LIGHT']:
  lamp.location.y*=-1
 target.y*=-1
 for lamp in [o for o in s.objects if o.type=='LIGHT']:point(lamp)
 c.location=target+Vector(( 126,-160,72));point(c);c.data.ortho_scale=80
 s.render.filepath=os.path.abspath('out/fairopposite%s.png'%ver)
 b.ops.render.render(write_still=True)
 target.y*=-1
 target.x=67;target.z=16
 for lamp in [o for o in s.objects if o.type=='LIGHT']:
  lamp.location.y*=-1;point(lamp)
 b.data.objects.remove(obj,do_unlink=True)
