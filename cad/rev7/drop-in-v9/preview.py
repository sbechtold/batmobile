import bpy
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def load(path,col):
 bpy.ops.wm.stl_import(filepath=str(path));o=bpy.context.selected_objects[0];m=bpy.data.materials.new(path.stem);m.diffuse_color=(*col,1);o.data.materials.append(m);return o
ch=load(P/'front-drive-test-chassis-v7-drop-in-assembly.stl',(.24,.28,.33))
g=load(P.parent.parent/'rev5/out/front-drive-compound-gear-test-assembly.stl',(.85,.45,.10))
cover=load(P.parent/'cover-v7/front-drive-one-piece-cover-v7-flat-assembly.stl',(.19,.65,.79))
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=43
cam.location=(-42,-42,51);cam.rotation_euler=(Vector((-59,-4,12))-cam.location).to_track_quat('-Z','Y').to_euler()
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.background_type='WORLD';sc.world.color=(.13,.13,.13);sc.render.resolution_x=1150;sc.render.resolution_y=850;sc.render.resolution_percentage=100
g.location.z=10;cover.hide_render=True
sc.render.filepath=str(P/'drop-in-gear-exploded-preview.png');bpy.ops.render.render(write_still=True)
g.location.z=0;cover.hide_render=False
sc.render.filepath=str(P/'drop-in-gear-installed-preview.png');bpy.ops.render.render(write_still=True)
