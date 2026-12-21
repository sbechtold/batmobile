import bpy
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def load(p):
 bpy.ops.wm.stl_import(filepath=str(p));o=bpy.context.selected_objects[0]
 m=bpy.data.materials.new('Graphite');m.diffuse_color=(.40,.43,.47,1);o.data.materials.append(m)
 if p.name=="shell.stl":
  for face in o.data.polygons:face.use_smooth=True
 return o
import sys
P=Path(sys.argv[-1]).resolve()
new=load(P/"shell.stl")
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO'
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.curvature_ridge_factor=.65;sc.display.shading.curvature_valley_factor=.65;sc.display.shading.background_type='WORLD';sc.world.color=(.12,.12,.12);sc.render.resolution_percentage=100
def render(n,loc,tgt,scale,res):
 cam.location=loc;cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale;sc.render.resolution_x=res[0];sc.render.resolution_y=res[1];sc.render.filepath=str(P/(n+'.png'));bpy.ops.render.render(write_still=True)
import math
def part(path,color,xyz=(0,0,0),angle=0):
 o=load(path.resolve());o.location=xyz;o.rotation_euler.x=math.radians(angle)
 o.data.materials[0].diffuse_color=(*color,1)
 return o
plate=part(P/'chassis.stl',(.11,.37,.48))
base=Path('print');kit=base/'matched23'
for x,offset in [(-72.12,26),(66.88,31)]:
 for sign in [-1,1]:
  for file,color in [(kit/'1-common/rear-rim-x2.stl',(.34,.36,.38)),(base/'base/batmobile-rear-tpu-tire.stl',(.043,.048,.057))]:
   part(file,color,(x,sign*offset,15.125),-90*sign)
render('side',(-1,-300,29),(-1,0,29),250,(1720,455))
render('bottom',(0,0,-320),(0,0,7),250,(1720,710))
render('assembled',(-197,-227,111),(0,0,26),262,(1600,885))
new.hide_render=True
for name,x,L in [('front',-72.12,82),('rear',66.88,92)]:
 o=part(P/'axles'/('B-'+name+'-'+str(L)+'mm.stl'),(.68,.72,.76),(x,-L/2,13.055))
 o.rotation_euler.z=math.pi/2
for path in [*Path('cad/rev7/cleanup-v10').glob('*.stl'),*Path('cad/rev6/out').glob('*strap-[01]-assembly.stl'),Path('cad/rev5/out/front-drive-compound-gear-test-assembly.stl')]:
 part(path,(.68,.52,.25) if 'compound' in path.name else (.46,.5,.56),(0,0,0 if 'battery' in path.name else 5.125))
part(kit/'1-common/front-bicone-x1.stl',(.82,.52,.23),(-72.12,.898390243295,15.125),90)
clip=part(Path('cad/rev6/out/motor-strap-0-assembly.stl'),(.46,.5,.56),(-78,6,5.125));clip.rotation_euler.z=math.pi
render('inside',(-15,-90,315),(-1,0,12),253,(1720,900))
