import bpy
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def load(path,material=(.4,.43,.47,1)):
 bpy.ops.wm.stl_import(filepath=str(path));o=bpy.context.selected_objects[0]
 m=bpy.data.materials.new(path.stem);m.diffuse_color=material;o.data.materials.append(m)
 for p in o.data.polygons:p.use_smooth=True
 return o
old=load(P.parent/'smooth-rear-v16/batmobile-body-v16-smooth-rear-assembly.stl')
new=load(P/'batmobile-body-v17-continuous-rear-drop-on-assembly.stl')
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO'
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.curvature_ridge_factor=.5;sc.display.shading.curvature_valley_factor=.5;sc.display.shading.background_type='WORLD';sc.world.color=(.12,.12,.12);sc.render.resolution_percentage=100
def render(n,loc,tgt,scale,res):
 cam.location=loc;cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale;sc.render.resolution_x=res[0];sc.render.resolution_y=res[1];sc.render.filepath=str(P/(n+'.png'));bpy.ops.render.render(write_still=True)
for o,h,n in [(old,new,'before'),(new,old,'after')]:
 o.hide_render=False;h.hide_render=True
 render(n+'-rear-quarter',(192,-178,112),(50,0,26),154,(1100,750))
 render(n+'-rear',(350,0,27),(80,0,27),106,(1100,740))
 render(n+'-side',(67,-300,28),(67,0,28),118,(1100,640))
 render(n+'-under',(155,-115,-130),(62,0,13),140,(1100,750))
