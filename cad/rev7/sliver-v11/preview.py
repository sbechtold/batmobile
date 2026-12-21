import bpy
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def load(path,col):
 bpy.ops.wm.stl_import(filepath=str(path));o=bpy.context.selected_objects[0];m=bpy.data.materials.new(path.stem);m.diffuse_color=(*col,1);o.data.materials.append(m);return o
old=load(P.parent/'cleanup-v10/batmobile-front-drive-chassis-v8-clean-assembly.stl',(.26,.29,.34))
new=load(P/'batmobile-front-drive-chassis-v9-no-sliver-assembly.stl',(.26,.29,.34))
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO'
cam.location=(-49,-31,35);cam.rotation_euler=(Vector((-69,-9,12))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=23
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.background_type='WORLD';sc.world.color=(.13,.13,.13);sc.render.resolution_x=850;sc.render.resolution_y=680;sc.render.resolution_percentage=100
for o,h,n in [(old,new,'before'),(new,old,'after')]:
 o.hide_render=False;h.hide_render=True;sc.render.filepath=str(P/(n+'.png'));bpy.ops.render.render(write_still=True)
