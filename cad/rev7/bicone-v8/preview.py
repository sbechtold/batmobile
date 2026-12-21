import bpy,math
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
mat=bpy.data.materials.new('PETG');mat.diffuse_color=(.82,.42,.11,1)
def load(p,loc,rot=(0,0,0)):
 bpy.ops.wm.stl_import(filepath=str(p));o=bpy.context.selected_objects[0];o.data.materials.append(mat);o.location=loc;o.rotation_euler=rot;return o
fn=P/'front-axle-bicone-gear-v8-tight.stl'
load(fn,(-8,0,0))
load(fn,(8,0,3.75),(math.pi,0,0))
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=35
cam.location=(0,-35,42);cam.rotation_euler=(Vector((0,0,1.6))-cam.location).to_track_quat('-Z','Y').to_euler()
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.background_type='WORLD';sc.world.color=(.13,.13,.13);sc.render.resolution_x=1100;sc.render.resolution_y=650;sc.render.resolution_percentage=100
sc.render.filepath=str(P/'bicone-gear-v8-preview.png');bpy.ops.render.render(write_still=True)
