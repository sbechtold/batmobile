import bpy
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def load(path,col):
 bpy.ops.wm.stl_import(filepath=str(path));o=bpy.context.selected_objects[0];m=bpy.data.materials.new(path.stem);m.diffuse_color=(*col,1);o.data.materials.append(m);return o
ch=load(P/'batmobile-front-drive-chassis-v8-clean-assembly.stl',(.23,.27,.32))
g=load(P.parent.parent/'rev5/out/front-drive-compound-gear-test-assembly.stl',(.85,.45,.10))
cover=load(P/'front-drive-one-piece-cover-v8-flange-relief-assembly.stl',(.19,.65,.79))
mot=load(P/'motor-can-visual.stl',(.58,.62,.68))
fl=load(P/'motor-flange-visual.stl',(.83,.25,.11))
hub=load(P/'motor-hub-visual.stl',(.18,.18,.20))
pin=load(P/'motor-pinion-visual.stl',(.18,.18,.20))
bevel=load(P.parent/'bicone-v8/front-axle-bicone-gear-v8-tight-assembly.stl',(.82,.47,.17))
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO'
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.background_type='WORLD';sc.world.color=(.13,.13,.13);sc.render.resolution_x=1300;sc.render.resolution_y=850;sc.render.resolution_percentage=100
def render(n,loc,target,scale):
 cam.location=loc;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale;sc.render.filepath=str(P/n);bpy.ops.render.render(write_still=True)
for o in [g,cover,mot,fl,hub,pin,bevel]:o.hide_render=True
render('chassis-v8-clean-preview.png',(6,-115,154),(-5,0,9),245)
render('insert-columns-v8-preview.png',(15,-94,98),(0,0,13),104)
render('drive-cradle-v8-clearance-preview.png',(-48,-40,52),(-66,-5,9),39)
for o in [g,cover,mot,fl,hub,pin,bevel]:o.hide_render=False
render('motor-flange-cover-v8-preview.png',(-28,-46,45),(-53,-2,16),43)
render('motor-flange-cover-v8-side-preview.png',(-53,-90,19),(-52,1,17),39)
