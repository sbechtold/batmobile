import bpy
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def load(p,c):
 bpy.ops.wm.stl_import(filepath=str(p));o=bpy.context.selected_objects[0];m=bpy.data.materials.new(p.stem);m.diffuse_color=(*c,1);o.data.materials.append(m)
load(P/'front-axle-bicone-gear-v8-tight-assembly.stl',(.87,.48,.13))
load(P.parent.parent/'rev5/out/front-drive-compound-gear-test-assembly.stl',(.28,.62,.77))
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=30
cam.location=(-46,-41,46);cam.rotation_euler=(Vector((-65,-3,10))-cam.location).to_track_quat('-Z','Y').to_euler()
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.background_type='WORLD';sc.world.color=(.14,.14,.14);sc.render.resolution_x=1000;sc.render.resolution_y=750;sc.render.resolution_percentage=100
sc.render.filepath=str(P/'bicone-gear-v8-mesh-preview.png');bpy.ops.render.render(write_still=True)
