import bpy
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def load(path,col):
 bpy.ops.wm.stl_import(filepath=str(path));o=bpy.context.selected_objects[0];m=bpy.data.materials.new(path.stem);m.diffuse_color=(*col,1);o.data.materials.append(m);return o
old=load(P.parent/'sliver-v11/batmobile-front-drive-chassis-v9-no-sliver-assembly.stl',(.27,.38,.48))
new=load(P/'batmobile-front-drive-chassis-v10-contoured-nose-assembly.stl',(.27,.38,.48))
shell=load(P.parent/'out/batmobile-drive-clearance-body-v6-assembly.stl',(.57,.59,.62))
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO'
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.background_type='WORLD';sc.world.color=(.13,.13,.13);sc.render.resolution_x=1100;sc.render.resolution_y=850;sc.render.resolution_percentage=100
def render(n,loc,tgt,scale):
 cam.location=loc;cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale;sc.render.filepath=str(P/(n+'.png'));bpy.ops.render.render(write_still=True)
for o,h,n in [(old,new,'before'),(new,old,'after')]:
 o.hide_render=False;h.hide_render=True;shell.hide_render=False
 render(n,(-190,-4,43),(-109,0,15),84)
 shell.hide_render=True
 render(n+'-plan',(-109,0,120),(-102,0,5),84)
# lower three-quarter to show underside
shell.hide_render=False;new.hide_render=False;old.hide_render=True
render('after-low',(-176,-40,2),(-106,0,12),88)
