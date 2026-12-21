import bpy,math
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent; F=P/'out'; OLD=P.parent/'rev5/out'; V5=P.parent/'rev6/out'
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(n,c):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);return m
def load(p,c):
 bpy.ops.wm.stl_import(filepath=str(p));o=bpy.context.selected_objects[0];o.data.materials.append(mat(p.stem,c));return o
def box(n,loc,scale,c):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=n;o.scale=scale;o.data.materials.append(mat(n,c))
def cyl(n,loc,r,h,axis,c):
 bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=h,location=loc)
 o=bpy.context.object;o.name=n;o.data.materials.append(mat(n,c))
 if axis=='X':o.rotation_euler.y=math.pi/2
 if axis=='Y':o.rotation_euler.x=math.pi/2
load(F/'batmobile-front-drive-chassis-v6-assembly.stl',(.21,.25,.30))
for n in ['motor-strap-0','motor-strap-1','motor-clip-mirror','battery-strap-0','battery-strap-1']:
 load(V5/(n+'-assembly.stl'),(.19,.67,.83))
load(OLD/'front-drive-compound-gear-test-assembly.stl',(.9,.43,.09))
load(F/'front-axle-bevel-gear-v6-tight-assembly.stl',(.9,.43,.09))
load(F/'front-drive-one-piece-cover-v6-assembly.stl',(.21,.67,.83))
cyl('Motor',(-28.25,3,19),12,33.5,'X',(.72,.74,.78))
cyl('Existing pinion',(-57.5,3,19),7.25,6,'X',(.14,.14,.14))
cyl('Flange',(-47.8,3,19),7.125,.7,'X',(.14,.14,.14))
box('Battery',(22,0,15),(51,26,17),(.77,.43,.13))
box('Switch flange',(80,0,6.75),(20,6,.5),(.14,.15,.16))
box('Switch body',(80,0,9.625),(10.5,6,5.25),(.12,.13,.14))
box('Slider',(80,0,4.25),(3.5,2.5,4.5),(.12,.13,.14))
for x in [-39,-15]:
 for y in [-14,20]:cyl('M2 screw head',(x,y,21.5),2,2,'Z',(.75,.76,.78))
for x in [6,38]:
 for y in [-17.1,17.1]:cyl('M2 screw head',(x,y,19),2,2,'Z',(.75,.76,.78))
for x in [72.5,87.5]:cyl('M2 switch screw',(x,0,8),2,2,'Z',(.75,.76,.78))
cyl('Front axle',(-72.12,0,10),2.15,60,'Y',(.65,.66,.68))
cyl('Rear axle',(66.88,0,15.125),2.15,100,'Y',(.65,.66,.68))
bpy.ops.object.camera_add();cam=bpy.context.object;sc=bpy.context.scene;sc.camera=cam
cam.data.type='ORTHO';cam.data.ortho_scale=235;cam.location=(-100,-180,265);cam.rotation_euler=(Vector((-5,0,9))-cam.location).to_track_quat('-Z','Y').to_euler()
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.background_type='WORLD'
sc.world.color=(.12,.12,.12);sc.render.resolution_x=1500;sc.render.resolution_y=850;sc.render.resolution_percentage=100
sc.render.filepath=str(F/'chassis-v6-assembly-preview.png');bpy.ops.render.render(write_still=True)

# Second actual-geometry render: underside with shell installed, chassis slightly lighter.
load(F/'batmobile-drive-clearance-body-v6-assembly.stl',(.055,.063,.078))
cam.location=(35,-150,-250);cam.rotation_euler=(Vector((-5,0,8))-cam.location).to_track_quat('-Z','Y').to_euler()
sc.render.filepath=str(F/'chassis-v6-underside-preview.png');bpy.ops.render.render(write_still=True)
