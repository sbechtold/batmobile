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
new=load(P/'batmobile-body-v21-cosmetic-refinement-assembly.stl')
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO'
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.curvature_ridge_factor=.65;sc.display.shading.curvature_valley_factor=.65;sc.display.shading.background_type='WORLD';sc.world.color=(.12,.12,.12);sc.render.resolution_percentage=100
def render(n,loc,tgt,scale,res):
 cam.location=loc;cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale;sc.render.resolution_x=res[0];sc.render.resolution_y=res[1];sc.render.filepath=str(P/(n+'.png'));bpy.ops.render.render(write_still=True)
render('rear-quarter',(192,-178,112),(50,0,26),165,(1100,750))
render('rear',(350,0,27),(80,0,27),106,(1100,740))
render('side',(0,-300,35),(0,0,28),246,(1400,660))
render('under',(150,-115,-190),(0,0,13),237,(1350,880))
render('front-quarter',(-220,-200,135),(0,0,22),255,(1200,780))
render('front-axle',(-72,-300,12),(-72,0,12),46,(1000,780))
render('rear-axle',(67,-300,17),(67,0,17),46,(1000,780))
render('rear-low',(220,-190,39),(42,0,25),190,(1200,760))
render('front',(-350,0,27),(-80,0,27),99,(1100,740))
render('top',(0,0,350),(0,0,20),246,(1400,620))
render('side-detail',(0,-300,19),(0,0,19),90,(1200,650))
