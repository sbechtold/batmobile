import bpy
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def load(p):
 bpy.ops.wm.stl_import(filepath=str(p));o=bpy.context.selected_objects[0]
 m=bpy.data.materials.new('Graphite');m.diffuse_color=(.40,.43,.47,1);o.data.materials.append(m)
 for p in o.data.polygons:p.use_smooth=True
 return o
import sys
P=Path(sys.argv[-1]).resolve()
new=load(P/"v24-assembly.stl")
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO'
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.curvature_ridge_factor=.65;sc.display.shading.curvature_valley_factor=.65;sc.display.shading.background_type='WORLD';sc.world.color=(.12,.12,.12);sc.render.resolution_percentage=100
def render(n,loc,tgt,scale,res):
 cam.location=loc;cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale;sc.render.resolution_x=res[0];sc.render.resolution_y=res[1];sc.render.filepath=str(P/(n+'.png'));bpy.ops.render.render(write_still=True)
render('side24',(-35,-220,64),(-5,0,21),121,(1250,630))
render('deck24',(142,-35,240),(72,0,33),119,(1100,920))
render('quarter24',(221,-168,135),(46,0,25),175,(1160,770))
render('full24',(-220,-200,135),(0,0,22),255,(1200,780))
