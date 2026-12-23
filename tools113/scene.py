import bpy,math,mathutils
from pathlib import Path
D=Path('out').resolve()
s=bpy.context.scene
for o in list(s.objects):
 if o.name.startswith(('V111-battery','V109-chassis','V107-hatch')):bpy.data.objects.remove(o,do_unlink=True)
 elif o.name=='battery':o.scale.x*=45/51;o.location.x=-31.25+27.24*45/51
 elif o.name in ('riser','switch-envelope','switch-slider'):o.location.x-=2.1
 elif o.name.startswith(('M2-bat','M2-hatch')):
  sign=1 if (o.matrix_world@o.data.vertices[0].co).y>0 else -1
  o.location.y+=sign*(1.8 if o.name.startswith('M2-bat') else 1.05)
def add(n,col,z=0):
 bpy.ops.wm.stl_import(filepath=str(D/(n+'.stl')))
 o=bpy.context.object;o.location.z=z
 m=bpy.data.materials.new(n);m.diffuse_color=(*col,1);o.data.materials.append(m)
 return o
b=add('V113-box',(.86,.26,.038));b.location=(-28.25,0,27.9);b.rotation_euler.x=math.pi
add('V113-chassis',(.22,.35,.48),5);add('V113-hatch',(.04,.67,.53),5)
for n,col in dict(Red=(.8,.012,.012),Yellow=(1,.69,.006),Black=(.009,.012,.016),Snap=(.095,.115,.15),TabA=(.78,.42,.12),TabB=(.78,.42,.12),LugA=(.78,.42,.12),LugB=(.78,.42,.12)).items():
 o=add('model113-'+n,col)
 if n in ('Red','Yellow','Black'):
  for p in o.data.polygons:p.use_smooth=True
for o in s.objects:
 if o.name.startswith('strap-motor'):o.data.materials[0].diffuse_color=(.18,.22,.27,1)
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.wm.save_as_mainfile(filepath=str(D/'V113.blend'),compress=True)
s.render.engine='CYCLES';s.cycles.samples=12;s.cycles.use_denoising=False;s.render.resolution_percentage=100;s.render.resolution_x=1350;s.render.resolution_y=810
s.world=bpy.data.worlds.new('studio');s.world.color=(.62,.7,.8)
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.clip_end=2000
for loc,power in [((20,-75,105),93000),((-60,40,-100),84000),((-85,75,105),88000)]:
 bpy.ops.object.light_add(type='AREA',location=loc);l=bpy.context.object;l.data.energy=power;l.data.shape='DISK';l.data.size=88;l.rotation_euler=(-l.location).to_track_quat('-Z','Y').to_euler()
for name,x,dist,vec in [('installed',-23,94,(.72,-1,.82)),('detail',-8,60,(.83,-1,.36)),('box',-28.25,100,(.83,-1,.54)),('interior',-28.25,100,(.83,-1,.72))]:
 if name=='box':
  for o in s.objects:
   if o.type=='MESH' and o!=b:o.hide_render=True
 if name=='interior':b.location.z=8.5;b.rotation_euler.x=0
 cam.data.ortho_scale=dist;v=mathutils.Vector(vec);cam.location=mathutils.Vector((x,0,18))+150*v;cam.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(D/('V113-'+name+'.png'));bpy.ops.render.render(write_still=True)
