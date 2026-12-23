import bpy,math,mathutils
from pathlib import Path
D=Path('out').resolve()
s=bpy.context.scene
for o in list(s.objects):
 if o.name.startswith(('V111-battery','V109-chassis','V107-hatch')):bpy.data.objects.remove(o,do_unlink=True)
 elif o.name=='battery':o.location.x-=3.3
 elif o.name in ('riser','switch-envelope','switch-slider'):o.location.x-=2.1
def add(n,col,z=0):
 bpy.ops.wm.stl_import(filepath=str(D/(n+'.stl')))
 o=bpy.context.object;o.location.z=z
 m=bpy.data.materials.new(n);m.diffuse_color=(*col,1);o.data.materials.append(m)
 return o
b=add('V112-bucket',(.86,.26,.038));b.location=(-31.725,0,28);b.rotation_euler.x=math.pi
add('V112-chassis',(.22,.35,.48),5);add('V112-hatch',(.04,.67,.53),5)
for n,col in dict(Red=(.8,.012,.012),Yellow=(1,.69,.006),Black=(.009,.012,.016),Snap=(.095,.115,.15),TabA=(.78,.42,.12),TabB=(.78,.42,.12),LugA=(.78,.42,.12),LugB=(.78,.42,.12)).items():
 o=add('preview-'+n,col)
 if n in ('Red','Yellow','Black'):
  for p in o.data.polygons:p.use_smooth=True
for o in s.objects:
 if o.name.startswith('strap-motor'):o.data.materials[0].diffuse_color=(.18,.22,.27,1)
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.wm.save_as_mainfile(filepath=str(D/'V112.blend'),compress=True)
s.render.engine='CYCLES';s.cycles.samples=12;s.cycles.use_denoising=False;s.render.resolution_percentage=100;s.render.resolution_x=1350;s.render.resolution_y=810
s.world=bpy.data.worlds.new('studio');s.world.color=(.62,.7,.8)
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.clip_end=2000
for loc,power in [((20,-75,105),93000),((-60,40,-100),84000),((-85,75,105),88000)]:
 bpy.ops.object.light_add(type='AREA',location=loc);l=bpy.context.object;l.data.energy=power;l.data.shape='DISK';l.data.size=88;l.rotation_euler=(-l.location).to_track_quat('-Z','Y').to_euler()
for name,x,dist,vec in [('V112-gap',0,71,(0,-.001,1)),('V112-route',-27,107,(.15,-.48,1)),('V112-angle',0,67,(-.48,-.5,1)),('V112-open',-4,74,(.001,-.18,1))]:
 if name=='V112-open':b.hide_render=True
 cam.data.ortho_scale=dist;v=mathutils.Vector(vec);cam.location=mathutils.Vector((x,0,19))+150*v;cam.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(D/(name+'.png'));bpy.ops.render.render(write_still=True)
