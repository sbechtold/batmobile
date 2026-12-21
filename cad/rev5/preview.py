import bpy,math
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent/'out'
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def material(n,col):
 m=bpy.data.materials.new(n);m.diffuse_color=(*col,1);return m
def load(n,col):
 bpy.ops.wm.stl_import(filepath=str(P/(n+'-assembly.stl')))
 o=bpy.context.selected_objects[0];o.name=n;o.data.materials.append(material(n,col));return o
def box(n,loc,scale,col):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=n;o.scale=scale;o.data.materials.append(material(n,col));return o
def cyl(n,loc,r,depth,axis,col):
 bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=depth,location=loc);o=bpy.context.object;o.name=n
 if axis=='X':o.rotation_euler.y=math.pi/2
 if axis=='Y':o.rotation_euler.x=math.pi/2
 o.data.materials.append(material(n,col));return o
load('batmobile-front-drive-chassis-v4',(.23,.27,.32))
load('front-drive-compound-gear-test',(.87,.50,.12));load('front-axle-bevel-gear-test',(.87,.50,.12))
for x in [-63.3,-52.2]:o=load('front-drive-bearing-keeper',(.35,.45,.53));o.location=(x,-4.8016,12)
cyl('Motor body',(-28.25,3,19),12,33.5,'X',(.72,.74,.78))
cyl('Existing pinion',(-57.5,3,19),7.25,6,'X',(.12,.12,.12))
cyl('Flange',(-47.8,3,19),7.125,.7,'X',(.12,.12,.12))
box('9V battery',(22,0,15),(51,26,17),(.73,.43,.13))
box('Switch',(80,0,10.9),(10.5,6,5.25),(.15,.16,.17))
cyl('Front axle',(-72.12,0,10),2.25,60,'Y',(.68,.72,.76))
cyl('Rear axle',(66.88,0,15.125),2.25,100,'Y',(.68,.72,.76))
bpy.ops.object.camera_add();cam=bpy.context.object;sc=bpy.context.scene;sc.camera=cam
cam.data.type='ORTHO';cam.data.ortho_scale=236;cam.location=(-155,-220,230);cam.rotation_euler=(Vector((0,0,10))-cam.location).to_track_quat('-Z','Y').to_euler()
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.background_type='WORLD'
sc.world.color=(.15,.15,.15);sc.render.resolution_x=1250;sc.render.resolution_y=820;sc.render.resolution_percentage=100
sc.render.filepath=str(P/'front-drive-layout.png');bpy.ops.render.render(write_still=True)
