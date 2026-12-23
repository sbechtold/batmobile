import bpy as b,os
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=20
s.cycles.use_denoising=False
s.render.resolution_x=900
s.render.resolution_y=540
s.world=b.data.worlds.new('Studio')
s.world.color=(.085,.095,.115)
target=Vector((34,32,31))
def point(o):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
for pos,power,size in [((126,92,125),220000,60),((-32,12,90),240000,34),((15,160,28),30000,52),((110,-55,105),340000,72)]:
 b.ops.object.light_add(type='AREA',location=pos)
 l=b.context.object;l.data.energy=power*.55;l.data.shape='RECTANGLE';l.data.size=size*2;l.data.size_y=size*.45;point(l)
b.ops.object.camera_add()
c=s.camera=b.context.object;c.data.type='ORTHO'
mat=b.data.materials.new('Graphite');mat.diffuse_color=(.115,.12,.14,1);mat.metallic=.48;mat.roughness=.29
import sys
lights=[(o,o.location.copy()) for o in s.objects if o.type=='LIGHT']
for ver in sys.argv[sys.argv.index('--')+1:]:
 b.ops.wm.stl_import(filepath=os.path.abspath('out/V%s-shell.stl'%ver))
 obj=b.context.object;obj.data.materials.append(mat)
 for name,vec,scale,loc,side in [('vent',(-100,100,74),66,(34,34,22),1),('detail',(-96,115,69),32,(34,32,34),1),('side',(-20,150,47),66,(39,33,29),1),('other',(-100,100,74),66,(34,34,22),-1)]:
  target=Vector(loc);target.y*=side
  for l,pos in lights:
   l.location=pos.copy();l.location.y*=side;point(l)
  c.location=target+Vector((vec[0],vec[1]*side,vec[2]));point(c);c.data.ortho_scale=scale
  s.render.filepath=os.path.abspath('out/line%s%s.png'%(name,ver))
  b.ops.render.render(write_still=True)
 b.data.objects.remove(obj,do_unlink=True)
