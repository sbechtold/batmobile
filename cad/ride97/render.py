import bpy,numpy as np
from pathlib import Path
from mathutils import Vector
D=Path('build/m97').resolve()
P=D/'parts'
P.mkdir(exist_ok=True)
s=bpy.context.scene
cam=s.camera
def view(name,offset=(0,-350,0),target=(0,0,26),span=246,h=704):
 cam.location=Vector(target)+Vector(offset)
 cam.rotation_euler=(-Vector(offset)).to_track_quat('-Z','Y').to_euler()
 cam.data.ortho_scale=span
 s.render.resolution_x=2460;s.render.resolution_y=h
 s.render.filepath=str(D/(name+'.png'))
 bpy.ops.render.render(write_still=True)
view('before')
def add(path,name,xyz,color):
 bpy.ops.wm.stl_import(filepath=str(path))
 o=bpy.context.object;o.name=name;o.location=xyz
 o.data.materials.append(bpy.data.materials[color])
 o.data.set_sharp_from_angle(angle=.67)
 for p in o.data.polygons:p.use_smooth=True
for o in list(s.objects):
 if o.type!='MESH':continue
 if o.name=='plate':bpy.data.objects.remove(o,do_unlink=True)
 elif o.name.startswith(('Batmobile','M2-body','battery','strap-battery','M2-bat')):o.location.z+=2
 elif o.name.startswith('switch'):o.location.z+=4.4
add(D/'chassis-bed.stl','plate',(0,0,5),'plate')
add('build/m96/Batmobile-V96-switch-riser.stl','riser',(-61,0,8.5),'cap')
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
  assert o.location.z==5 and np.array_equal(a,np.fromfile('old/Batmobile-V95-shell.stl','3f4,(3,3)f4,u2',offset=84)['f1'])
  continue
 a+=np.array(o.location)
 print(o.name,'min Z',a[:,:,2].min())
 if not o.name.startswith(('Tire','Rim')):assert a[:,:,2].min()>=4.999
 b=np.zeros(len(a),dtype='3f4,(3,3)f4,u2');b['f1']=a
 (P/(o.name+'.stl')).write_bytes(bytes(80)+len(a).to_bytes(4,'little')+b.tobytes())
assert len(list(P.glob('*.stl')))==58
view('after')
body.hide_render=True
view('deck',(-90,-299,240),(0,0,14),243,1240)
body.hide_render=False
view('assembled',(-114,-350,137),(0,0,25),250,1170)
bpy.ops.object.select_all(action='DESELECT')
body.select_set(True);bpy.context.view_layer.objects.active=body
bpy.ops.wm.save_as_mainfile(filepath=str(D/'Batmobile-V97-assembly.blend'),compress=True)
