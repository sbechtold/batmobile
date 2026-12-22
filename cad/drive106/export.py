import bpy,math
from mathutils import Vector
from pathlib import Path
D=Path('.').resolve()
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

a=add('V102-compound-7T',(63.405,4.801609756705,15.125),(0,90,180),(.94,.44,.075))
b=add('V106-axle-14T',(66.88,-5.698390243295,15.125),(90,0,180),(.045,.6,.51))
for tag,y,rot in [('mount',-12.4,-90),('hub',-5.698390243295,90)]:
 o=add('V105-spring-seat',(66.88,y,15.125),(rot,0,0),(1,.7,0))
 o.name='cup-'+tag
import numpy as np
P=D/'parts'
P.mkdir(exist_ok=True)
bpy.context.view_layer.update()
for o in s.objects:
 if o.type!='MESH' or o.name.startswith(('gear10','gear18')):continue
 v=np.empty(len(o.data.vertices)*3,'f');o.data.vertices.foreach_get('co',v)
 f=np.empty(len(o.data.loops),'i');o.data.loops.foreach_get('vertex_index',f)
 w=np.array(o.matrix_world)
 xyz=(v.reshape(-1,3)@w[:3,:3].T+w[:3,3])[f].reshape(-1,3,3)
 arr=np.zeros(len(xyz),dtype='3f4,(3,3)f4,u2');arr['f1']=xyz
 (P/(o.name+'.stl')).write_bytes(bytes(80)+len(arr).to_bytes(4,'little')+arr.tobytes())

