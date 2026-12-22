import bpy,math
from mathutils import Vector
from pathlib import Path
D=Path('build/m102').resolve()
s=bpy.context.scene
cam=s.camera
s.render.resolution_x=1500;s.render.resolution_y=980
def render(name,t,v,span):
 cam.location=Vector(t)+Vector(v)
 cam.rotation_euler=(-Vector(v)).to_track_quat('-Z','Y').to_euler()
 cam.data.ortho_scale=span
 s.render.filepath=str(D/(name+'.png'))
 bpy.ops.render.render(write_still=True)
for o in list(s.objects):
 if o.type=='MESH':o.hide_render=True
old=bpy.data.objects['gear10'];old.hide_render=True
def add(name,loc,ang,color):
 bpy.ops.wm.stl_import(filepath=str(D/(name+'.stl')))
 o=bpy.context.object;o.location=loc;o.rotation_euler=tuple(math.radians(x) for x in ang)
 m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);o.data.materials.append(m)
 return o
target=(61.45,4.802,15.125)
prev=add('../m99/V99-compound-7T',(62.805,4.801609756705,15.125),(0,90,180),(.94,.44,.075))
render('v99',target,(100,130,82),16)
bpy.data.objects.remove(prev,do_unlink=True)
a=add('V102-compound-7T',(63.405,4.801609756705,15.125),(0,90,180),(.94,.44,.075))
render('v102',target,(100,130,82),16)
b=add('V102-axle-14T',(66.88,-5.698390243295,15.125),(90,0,180),(.045,.6,.51))
for o in s.objects:
 if o.type=='MESH':o.hide_render=o.name.startswith(('Batmobile','gear10','gear18'))
render('mounted',(60,1,15),(14,48,145),47)
