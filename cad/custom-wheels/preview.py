import bpy
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent/'out'
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def mat(n,c):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);return m
rubber=mat('TPU black',(.035,.042,.05))
rim=mat('PETG dark graphite',(.30,.34,.39))
def load(n,loc,m):
 bpy.ops.wm.stl_import(filepath=str(P/(n+'.stl')))
 o=bpy.context.selected_objects[0];o.location=loc;o.data.materials.append(m)
 for p in o.data.polygons:p.use_smooth=True
 return o
# front / rear assemblies and exploded view of rear
load('batmobile-front-petg-rim',(-31,-5,0),rim)
load('batmobile-front-tpu-tire',(-31,-5,0),rubber)
load('batmobile-rear-petg-rim',(-4,-5,0),rim)
load('batmobile-rear-tpu-tire',(-4,-5,0),rubber)
load('batmobile-rear-petg-rim',(30,-5,0),rim)
load('batmobile-rear-tpu-tire',(62,-5,0),rubber)
sc=bpy.context.scene
bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam
cam.data.type='ORTHO';cam.data.ortho_scale=132;cam.location=(10,-106,141);cam.rotation_euler=(Vector((14,-5,8))-cam.location).to_track_quat('-Z','Y').to_euler()
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.background_type='WORLD'
sc.display.shading.show_shadows=True;sc.world.color=(.17,.17,.17)
sc.render.resolution_x=1550;sc.render.resolution_y=720;sc.render.resolution_percentage=100
sc.render.filepath=str(P/'batmobile-wheel-assembly-preview.png');bpy.ops.render.render(write_still=True)
