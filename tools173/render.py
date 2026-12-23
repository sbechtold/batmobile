import bpy as b,os
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=10
s.cycles.use_denoising=False
s.render.resolution_x=1060
s.render.resolution_y=620
s.world=b.data.worlds.new('Studio')
s.world.color=(.18,.19,.21)
target=Vector((9,0,36))
def point(o):o.rotation_euler=(target-o.location).to_track_quat('-Z','Y').to_euler()
for pos,power,size in [((-175,70,82),170000,63),((-45,-20,97),205000,34),((-202,-100,55),180000,84),((110,-55,105),340000,72)]:
 b.ops.object.light_add(type='AREA',location=pos)
 l=b.context.object;l.data.energy=power*.55;l.data.shape='RECTANGLE';l.data.size=size*2;l.data.size_y=size*.45;point(l)
b.ops.object.camera_add()
c=s.camera=b.context.object;c.data.type='ORTHO'
mat=b.data.materials.new('Graphite');mat.diffuse_color=(.35,.36,.37,1);mat.metallic=.18;mat.roughness=.38
import sys
lights=[(o,o.location.copy()) for o in s.objects if o.type=='LIGHT']
for ver in sys.argv[sys.argv.index('--')+1:]:
 b.ops.wm.stl_import(filepath=os.path.abspath('out/V%s-shell.stl'%ver))
 obj=b.context.object;obj.data.materials.append(mat)
 for name,vec,scale,loc,side in [("side",(-125,-75,120),34,(-92,12,23),1),("hood",(0,-.01,200),71,(-90,0,22),1),("ref",(-150,45,118),54,(-97,0,18),1),("front",(-150,-5,44),89,(-96,0,17),1),("angle",(-125,75,120),34,(-92,-12,23),1)]:
  target=Vector(loc);target.y*=side
  for l,pos in lights:
   l.location=pos.copy();l.location.y*=side;point(l)
  c.location=target+Vector((vec[0],vec[1]*side,vec[2]));point(c);
  if name=="hood":c.rotation_euler=(0,0,-1.570796327)
  if name in ("ref","hood","front","angle","side"):s.render.resolution_y=960
  else:s.render.resolution_y=620
  c.data.ortho_scale=scale
  s.render.filepath=os.path.abspath('out/sideview%s%s.png'%(name,ver))
  b.ops.render.render(write_still=True)
 b.data.objects.remove(obj,do_unlink=True)
