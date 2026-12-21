import bpy
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def load(p):
 bpy.ops.wm.stl_import(filepath=str(p));o=bpy.context.selected_objects[0]
 m=bpy.data.materials.new('Graphite');m.diffuse_color=(.18,.21,.25,1);o.data.materials.append(m)
 if p.name=="shell.stl":
  bpy.ops.object.shade_smooth_by_angle(angle=.66)
 return o
import sys
P=Path(sys.argv[-1]).resolve()
new=load(P/"shell.stl")
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO'
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type="WORLD";sc.display.shading.curvature_ridge_factor=.65;sc.display.shading.curvature_valley_factor=.65;sc.display.shading.background_type='WORLD';sc.world.color=(.12,.12,.12);sc.render.resolution_percentage=100
sc.display.shading.studio_light='paint.sl';sc.display.shading.cavity_type='BOTH';sc.display.shading.curvature_ridge_factor=.35;sc.display.shading.curvature_valley_factor=.42
def render(n,loc,tgt,scale,res):
 cam.location=loc;cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale;sc.render.resolution_x=res[0];sc.render.resolution_y=res[1];sc.render.filepath=str(P/(n+'.png'));bpy.ops.render.render(write_still=True)
import math
def part(path,color,xyz=(0,0,0),angle=0):
 o=load(path.resolve());o.location=xyz;o.rotation_euler.x=math.radians(angle)
 o.data.materials[0].diffuse_color=(*color,1)
 return o
base=Path('print');kit=base/'matched23'
for x,offset in [(-72.12,26),(66.88,31)]:
 for sign in [-1,1]:
  for file,color in [(P/'rim.stl',(.34,.36,.38)),(P/('front-tire.stl' if x<0 else 'tire.stl'),(.043,.048,.057))]:
   part(file,color,(x,sign*offset,13 if x<0 else 15.125),-90*sign)
render('side',(-1,-300,29),(-1,0,29),250,(1720,455))
render("low",(-152,-188,59),(-84,-20,16),83,(1160,855))
render("edge",(-238,-50,69),(-88,-18,18),74,(1160,855))
render("sweep",(-192,-133,79),(-85,-21,17),84,(1160,855))
render("plan",(-55,0,325),(-55,0,0),124,(1380,1040))
render("high",(-192,-119,195),(-51,0,19),150,(1450,1030))
cam.data.type='PERSP'
cam.data.lens=29.5
render("perspective",(-171,-2,29),(-95,0,18.5),96,(1320,740))
