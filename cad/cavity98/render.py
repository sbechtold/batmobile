import bpy,numpy as np
from pathlib import Path
from mathutils import Vector
D=Path('build/m98').resolve()
P=D/'parts'
P.mkdir(exist_ok=True)
s=bpy.context.scene
cam=s.camera
def view(name,offset,target,span,h):
 cam.location=Vector(target)+Vector(offset)
 cam.rotation_euler=(-Vector(offset)).to_track_quat('-Z','Y').to_euler()
 cam.data.ortho_scale=span
 s.render.resolution_x=2200;s.render.resolution_y=h
 s.render.filepath=str(D/(name+'.png'))
 bpy.ops.render.render(write_still=True)
def underside(n):
 view(n,(0,-.001,-350),(0,0,15),244,980)
 view(n+'hood',(-52,-96,-350),(-67,0,16),87,1560)
for o in s.objects:
 if o.type=='MESH':
  o.hide_render=not o.name.startswith('Batmobile')
  if not o.hide_render:body=o
underside('before')
mat=body.data.materials[0]
for o in [body,bpy.data.objects['strap-motor0'],bpy.data.objects['strap-clip']]:
 bpy.data.objects.remove(o,do_unlink=True)
bpy.ops.wm.stl_import(filepath=str(D/'Batmobile-V98-shell.stl'))
body=bpy.context.object;body.location.z=5
body.data.materials.append(mat);body.data.set_sharp_from_angle(angle=.67)
for p in body.data.polygons:p.use_smooth=True
underside('after')
strap=bpy.data.objects['strap-motor1'].copy()
strap.name='strap-aft'
s.collection.objects.link(strap);strap.location.x+=24
for o in s.objects:o.hide_render=False
bpy.context.view_layer.update()
for o in s.objects:
 if o.type!='MESH':continue
 v=np.empty(len(o.data.vertices)*3,'f')
 o.data.vertices.foreach_get('co',v)
 f=np.empty(len(o.data.loops),'i')
 o.data.loops.foreach_get('vertex_index',f)
 a=v.reshape(-1,3)[f].reshape(-1,3,3)
 if o.name.startswith('Batmobile'):
  body=o
  assert o.location.z==5 and np.array_equal(a,np.fromfile('build/m98/Batmobile-V98-shell.stl','3f4,(3,3)f4,u2',offset=84)['f1'])
  continue
 a+=np.array(o.location)
 print(o.name,'min Z',a[:,:,2].min())
 if not o.name.startswith(('Tire','Rim')):assert a[:,:,2].min()>=4.999
 b=np.zeros(len(a),dtype='3f4,(3,3)f4,u2');b['f1']=a
 (P/(o.name+'.stl')).write_bytes(bytes(80)+len(a).to_bytes(4,'little')+b.tobytes())
assert len(list(P.glob('*.stl')))==57
body.hide_render=True
view("straps",(40,-150,180),(24,-1,23),95,1300)
view('deck',(-90,-299,240),(0,0,14),243,1240)
body.hide_render=False
view('assembled',(-114,-350,137),(0,0,25),250,1170)
bpy.ops.object.select_all(action='DESELECT')
body.select_set(True);bpy.context.view_layer.objects.active=body
bpy.ops.wm.save_as_mainfile(filepath=str(D/'Batmobile-V98-assembly.blend'),compress=True)
