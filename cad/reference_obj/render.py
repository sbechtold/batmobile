"""Render private OBJ using study43 cameras. Blender 4.x."""
import bpy,sys,math
from pathlib import Path
from mathutils import Vector,Matrix
source,P=map(lambda s:Path(s).resolve(),sys.argv[-2:])
P.mkdir(exist_ok=True,parents=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.obj_import(filepath=str(source))
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
print('Imported',len(meshes),sum(len(o.data.vertices) for o in meshes),sum(len(o.data.polygons) for o in meshes),flush=True)
k=139/(2.2+1.872826)
transform=Matrix.Translation((-72.12+2.2*k,0,.006674*k)) @ Matrix.Rotation(-math.pi/2,4,'Z') @ Matrix.Scale(k,4)
m=bpy.data.materials.new('Graphite')
m.diffuse_color=(.18,.21,.25,1)
for o in meshes:
 o.matrix_world=transform @ o.matrix_world
 o.data.materials.clear()
 o.data.materials.append(m)
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO'
sc.world=bpy.data.worlds.new("Studio")
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type="WORLD";sc.display.shading.curvature_ridge_factor=.65;sc.display.shading.curvature_valley_factor=.65;sc.display.shading.background_type='WORLD';sc.world.color=(.12,.12,.12);sc.render.resolution_percentage=100
sc.display.shading.studio_light='paint.sl';sc.display.shading.cavity_type='BOTH';sc.display.shading.curvature_ridge_factor=.35;sc.display.shading.curvature_valley_factor=.42
def render(n,loc,tgt,scale,res):
 cam.location=loc;cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale;sc.render.resolution_x=res[0];sc.render.resolution_y=res[1];sc.render.filepath=str(P/(n+'.png'));bpy.ops.render.render(write_still=True)
render('side',(-1,-300,29),(-1,0,29),250,(1720,455))
render("sweep",(-192,-133,79),(-85,-21,17),84,(1160,855))
render("high",(-192,-119,195),(-51,0,19),150,(1450,1030))
# Extend the shared plan crop to fit the longer nose on both cars.
render("plan",(-58,0,325),(-58,0,0),136,(1380,1040))
