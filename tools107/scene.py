import bpy,math,mathutils
from pathlib import Path
D=Path('out').resolve()
s=bpy.context.scene
def mat(o,c):
 m=bpy.data.materials.new(o.name);m.diffuse_color=(*c,1);o.data.materials.clear();o.data.materials.append(m)
for o in list(s.objects):
 if o.type!='MESH' or o.name=='plate' or o.name.startswith('Batmobile'):bpy.data.objects.remove(o,do_unlink=True);continue
 if o.name=='battery':o.location.x-=1.26
 mat(o,(.025,.05,.075) if o.name.startswith(('M2','Tire','battery')) else (.38,.47,.52) if o.name.startswith(('motor','shaft','Rim')) else (.86,.39,.065) if o.name.startswith(('strap','cup')) else (.04,.47,.4))
 bpy.ops.object.select_all(action='DESELECT');o.select_set(True)
 bpy.ops.wm.stl_export(filepath=str(D/(o.name+'.mesh')),export_selected_objects=True)
def add(name,color):
 bpy.ops.wm.stl_import(filepath=str(D/('V107-'+name+'.stl')));o=bpy.context.object;o.location.z=5;mat(o,color);return o
c=add('chassis',(.29,.45,.59));h=add('hatch',(.04,.67,.53));shell=add('shell',(.12,.17,.23));shell.hide_render=True;shell.hide_set(True)
for a in [-1,1]:
 for x,y in [(21,21),(-27.24,16.8)]:
  for r,z,d in [(2,6.1,2),(1,10.1,6)]:
   bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=r,depth=d,location=(x,y*a,z));o=bpy.context.object;o.name='M2-hatch' if x<0 else 'M2-middle';mat(o,(.015,.025,.035))
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.wm.save_as_mainfile(filepath=str(D/'V107.blend'),compress=True)
s.render.engine='CYCLES';s.cycles.samples=10;s.cycles.use_denoising=False;s.render.resolution_percentage=100;s.render.resolution_x=1550;s.render.resolution_y=710
s.world=bpy.data.worlds.new('studio');s.world.color=(.65,.7,.8)
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.clip_end=2000
for side in [-1,1]:
 bpy.ops.object.light_add(type='AREA',location=(-50,-60,side*145));l=bpy.context.object;l.data.energy=270000;l.data.shape='DISK';l.data.size=115;l.rotation_euler=(-l.location).to_track_quat('-Z','Y').to_euler()
for name,x,dist,vec in [('base',-3,221,(0,0,-1)),('inside',-22,141,(0,-.56,1)),('access',-24,116,(0,0,-1))]:
 if name=='access':
  for o in s.objects:
   if o==h or o.name.startswith('M2-hatch'):o.hide_render=True
 cam.data.ortho_scale=dist;v=mathutils.Vector(vec);cam.location=mathutils.Vector((x,0,14))+200*v;cam.rotation_euler=(math.pi,0,0) if vec[2]<0 else (-v).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(D/(name+'.png'));bpy.ops.render.render(write_still=True)
