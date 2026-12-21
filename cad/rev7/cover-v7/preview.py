import bpy
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
bpy.ops.wm.stl_import(filepath=str(P/'front-drive-one-piece-cover-v7-flat.stl'))
o=bpy.context.selected_objects[0];m=bpy.data.materials.new('PETG');m.diffuse_color=(.18,.65,.80,1);o.data.materials.append(m)
sc=bpy.context.scene
bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=27
cam.location=(5,-22,38);cam.rotation_euler=(Vector((0,0,1.4))-cam.location).to_track_quat('-Z','Y').to_euler()
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.background_type='WORLD';sc.world.color=(.16,.16,.16);sc.render.resolution_x=750;sc.render.resolution_y=650;sc.render.resolution_percentage=100;sc.render.filepath=str(P/'front-drive-cover-v7-preview.png');bpy.ops.render.render(write_still=True)
