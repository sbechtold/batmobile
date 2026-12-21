import bpy, math, sys
from mathutils import Vector
from pathlib import Path
p=Path.cwd()/'output'
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
def mat(name,color,metal=0,rough=.4):
 m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
 bs=m.node_tree.nodes.get('Principled BSDF'); bs.inputs['Base Color'].default_value=(*color,1); bs.inputs['Metallic'].default_value=metal; bs.inputs['Roughness'].default_value=rough
 return m
bodymat=mat('Graphite',(.045,.055,.075),.65,.29)
basemat=mat('Chassis',(.25,.29,.36),.35)
motor=mat('Motor tray',(.68,.35,.105),.35)
rubber=mat('Rubber',(.022,.023,.026),0,.85)
hubmat=mat('Hub',(.32,.34,.37),.7,.32)
def imp(file,material):
 try: bpy.ops.wm.stl_import(filepath=str(p/file))
 except: bpy.ops.import_mesh.stl(filepath=str(p/file))
 obj=bpy.context.object; obj.data.materials.append(material); return obj
body=imp('_body.stl',bodymat); chassis=imp('_chassis.stl',basemat); tray=imp('_mount.stl',motor)
for i in range(4): imp('_wheel%d.stl'%i,rubber)
def cyl(name,r,depth,loc,material):
 bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=depth,location=loc,rotation=(math.pi/2,0,0))
 ob=bpy.context.object; ob.name=name; ob.data.materials.append(material); return ob
for x,z,t,w,r in [(-75,10,68,12,5),(75,15.125,84,16,8)]:
 cyl('axle',2.4,t+w-1,(x,0,z),hubmat)
 for s in [-1,1]:
  cyl('hub',r,1,(x,s*(t/2+w/2+.18),z),hubmat)
# Ground plane
floor=mat('Studio ground',(.16,.19,.23),0,.7)
bpy.ops.mesh.primitive_plane_add(size=1600,location=(0,0,-.15)); bpy.context.object.data.materials.append(floor)
def aim(ob,at): ob.rotation_euler=(Vector(at)-ob.location).to_track_quat('-Z','Y').to_euler()
def area(name,pos,power,size):
 bpy.ops.object.light_add(type='AREA',location=pos); a=bpy.context.object;a.name=name;a.data.energy=power;a.data.shape='DISK';a.data.size=size;aim(a,(0,0,20))
area('Key',(-180,-180,260),1900000,230)
area('Fill',(150,90,160),1500000,200)
area('Rim',(60,170,230),1800000,150)
bpy.ops.object.camera_add(location=(-330,-290,210)); cam=bpy.context.object; cam.data.type='ORTHO'; cam.data.ortho_scale=335;cam.data.clip_end=2000; aim(cam,(0,0,20));bpy.context.scene.camera=cam
scene=bpy.context.scene; scene.render.engine='CYCLES';scene.cycles.samples=32;scene.cycles.use_denoising=False
scene.world.color=(.35,.35,.35);scene.render.resolution_x=1200;scene.render.resolution_y=720;scene.render.resolution_percentage=100
scene.view_settings.view_transform='AgX'
scene.render.image_settings.file_format='PNG'
scene.render.filepath=str(p/'_assembled.png');bpy.ops.render.render(write_still=True)
body.location.z+=58
cam.location=(-310,-330,260);aim(cam,(0,0,55));cam.data.ortho_scale=390
scene.render.filepath=str(p/'_exploded.png');bpy.ops.render.render(write_still=True)
