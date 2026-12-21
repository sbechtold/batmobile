import bpy,sys
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def load(path):
 bpy.ops.wm.stl_import(filepath=str(path));o=bpy.context.selected_objects[0]
 m=bpy.data.materials.new('Graphite');m.diffuse_color=(.40,.43,.47,1);o.data.materials.append(m)
 for p in o.data.polygons:p.use_smooth=True
 return o
old=load(P.parent/'simplified-shell-v15/batmobile-body-v15-simplified-interior-assembly.stl')
new=None
if (P/'batmobile-body-v16-smooth-rear-assembly.stl').exists():new=load(P/'batmobile-body-v16-smooth-rear-assembly.stl')
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO'
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.curvature_ridge_factor=.8;sc.display.shading.curvature_valley_factor=.8;sc.display.shading.background_type='WORLD';sc.world.color=(.12,.12,.12);sc.render.resolution_percentage=100
def render(n,loc,tgt,scale,res):
 cam.location=loc;cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale;sc.render.resolution_x=res[0];sc.render.resolution_y=res[1];sc.render.filepath=str(P/(n+'.png'));bpy.ops.render.render(write_still=True)
for o,h,n in [(old,new,'before')]+([(new,old,'after')] if new else []):
 o.hide_render=False
 if h:h.hide_render=True
 render(n+'-rear',(350,0,27),(80,0,27),106,(1100,740))
 render(n+'-rear-quarter',(190,-180,100),(55,0,25),160,(1100,740))
 render(n+'-front-quarter',(-220,-200,135),(0,0,22),255,(1200,780))
 render(n+'-top',(0,0,300),(0,0,25),250,(1200,630))
