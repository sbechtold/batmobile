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
new=load(P/"v25-assembly.stl")
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO'
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.curvature_ridge_factor=.65;sc.display.shading.curvature_valley_factor=.65;sc.display.shading.background_type='WORLD';sc.world.color=(.12,.12,.12);sc.render.resolution_percentage=100
def render(n,loc,tgt,scale,res):
 cam.location=loc;cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale;sc.render.resolution_x=res[0];sc.render.resolution_y=res[1];sc.render.filepath=str(P/(n+'.png'));bpy.ops.render.render(write_still=True)
render('nose25',(-240,-7,39),(-93,0,22),54,(1040,710))
render('side25',(-47,-225,67),(1,-34,19),74,(1040,710))
render('roof25',(-103,-46,79),(27,0,48),55,(1040,710))
render('hood25',(-197,-38,143),(-63,0,31),113,(1040,710))
render('full25',(-234,-186,143),(0,0,23),248,(1700,940))
