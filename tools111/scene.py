import bpy,math,mathutils
from pathlib import Path
D=Path('out').resolve()
s=bpy.context.scene
for o in list(s.objects):
 if o.name.startswith('strap-battery'):bpy.data.objects.remove(o,do_unlink=True)
bpy.ops.wm.stl_import(filepath=str(D/'V111-battery-bucket.stl'))
b=bpy.context.object;b.location=(-25.5,0,28);b.rotation_euler=(math.pi,0,0)
m=bpy.data.materials.new('Battery enclosure');m.diffuse_color=(.92,.32,.055,1);b.data.materials.append(m)
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.wm.save_as_mainfile(filepath=str(D/'V111.blend'),compress=True)
s.render.engine='CYCLES';s.cycles.samples=12;s.cycles.use_denoising=False;s.render.resolution_percentage=100;s.render.resolution_x=1350;s.render.resolution_y=810
s.world=bpy.data.worlds.new('studio');s.world.color=(.62,.7,.8)
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.clip_end=2000
for loc,power in [((20,-75,105),155000),((-60,40,-100),135000),((-85,75,105),120000)]:
 bpy.ops.object.light_add(type='AREA',location=loc);l=bpy.context.object;l.data.energy=power;l.data.shape='DISK';l.data.size=88;l.rotation_euler=(-l.location).to_track_quat('-Z','Y').to_euler()
for name,x,dist,vec in [('V111-installed',-26,104,(.31,-1,1.4)),('V111-top',-25.5,92,(0,-.001,1)),('V111-bucket',-25.5,99,(.45,-1,-.85))]:
 if name=='V111-bucket':
  for o in s.objects:
   if o.type=='MESH' and o!=b:o.hide_render=True
  b.location.z=9;b.rotation_euler.x=0;vec=(.45,-1,.85)
 cam.data.ortho_scale=dist;v=mathutils.Vector(vec);cam.location=mathutils.Vector((x,0,18))+150*v;cam.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(D/(name+'.png'));bpy.ops.render.render(write_still=True)
