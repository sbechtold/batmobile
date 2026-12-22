import bpy,math,os
from mathutils import Vector
from math import sin,cos,pi
s=bpy.context.scene
s.render.engine='CYCLES'
s.cycles.samples=int(os.getenv('N','56'))
s.cycles.use_denoising=False
s.render.resolution_percentage=100
s.render.film_transparent=False
s.render.image_settings.file_format='PNG'
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
s.view_settings.exposure=-1.25
s.cycles.max_bounces=4
s.cycles.sample_clamp_indirect=2
s.world=bpy.data.worlds.new('studio')
s.world.color=(.5,.55,.63)
cam=s.camera
cam.data.type='ORTHO'
def paint(o,col,metal=0,rough=.34):
 m=bpy.data.materials.new(o.name)
 m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=(*col,1)
 p.inputs['Metallic'].default_value=metal
 p.inputs['Roughness'].default_value=rough
 o.data.materials.clear()
 o.data.materials.append(m)
for o in list(s.objects):
 if o.type=='LIGHT' or o.name.startswith(('Batmobile','gear10','gear18')):o.hide_render=True
 elif o.type=='MESH':
  if o.name.startswith('M2'):paint(o,(.09,.12,.15),.75)
  elif o.name=='shaft-rear':paint(o,(.44,.54,.65),.45)
  elif o.name.startswith(('cover','cap-')):paint(o,(.21,.31,.46))
  else:paint(o,(.075,.105,.16))
def add(n,pos,rot,col):
 bpy.ops.wm.stl_import(filepath=os.path.abspath(n+'.stl'))
 o=bpy.context.object
 o.location=pos
 o.rotation_euler=tuple(math.radians(x) for x in rot)
 paint(o,col)
 return o
X,Z=66.88,15.125
y=-5.698390243295
add('V102-compound-7T',(63.405,4.801609756705,Z),(0,90,180),(.98,.265,.025))
add('V102-axle-14T',(X,y,Z),(90,0,180),(.018,.48,.38))
cups=[add('V104-spring-seat',(X,Y,Z),(ang,0,0),(.99,.63,.045)) for Y,ang in [(-12.4,-90),(y,90)]]
c=bpy.data.curves.new('Coil','CURVE')
c.dimensions='3D'
c.bevel_depth=.25
c.bevel_resolution=6
c.use_fill_caps=True
p=c.splines.new('POLY')
p.points.add(800)
for i,q in enumerate(p.points):
 u=i/800
 a=2*pi*(.14-4*u)
 q.co=(X+2.75*cos(a),-11.65+(y-.75+11.65)*u,Z+2.75*sin(a),1)
spring=bpy.data.objects.new('Spring',c)
s.collection.objects.link(spring)
paint(spring,(.79,.83,.91),.84,.22)
def aim(o,target,v):
 o.location=Vector(target)+Vector(v)
 o.rotation_euler=(-Vector(v)).to_track_quat('-Z','Y').to_euler()
for vec,size,power in [((25,-20,35),32,29000),((-20,15,20),18,17000),((10,30,5),17,8500)]:
 bpy.ops.object.light_add(type='AREA')
 l=bpy.context.object
 l.data.energy=power
 l.data.size=size
 aim(l,(66,-5,15),vec)
def view(name,target,v,span):
 aim(cam,target,v)
 cam.data.ortho_scale=span
 s.render.resolution_x=int(os.getenv('W','1680'))
 s.render.resolution_y=int(s.render.resolution_x*.625)
 s.render.filepath=os.path.abspath('V104-'+name+'.png')
 bpy.ops.render.render(write_still=True)
if not os.getenv('SECTION_ONLY'):view('installed',(61,0,15.5),(48,-8,87),46)
bpy.ops.mesh.primitive_cube_add(size=20,location=(X+10,-9,Z))
cutter=bpy.context.object
cutter.hide_render=True
for o in cups:
 m=o.modifiers.new('section','BOOLEAN')
 m.operation='DIFFERENCE'
 m.object=cutter
view('spring-detail',(X,-8.55,Z),(95,0,0),16)
