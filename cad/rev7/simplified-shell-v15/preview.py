import bpy
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def load(path,col):
 bpy.ops.wm.stl_import(filepath=str(path));o=bpy.context.selected_objects[0];m=bpy.data.materials.new(path.stem);m.diffuse_color=(*col,1);o.data.materials.append(m);return o
old=load(P.parent/'out/batmobile-drive-clearance-body-v6-assembly.stl',(.57,.61,.65))
new=load(P/'batmobile-body-v15-simplified-interior-assembly.stl',(.57,.61,.65))
ch=load(P.parent/'front-bore-v14/batmobile-front-drive-chassis-v14-front-bore-5p5-assembly.stl',(.23,.33,.42));ch.hide_render=True
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO'
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type='BOTH';sc.display.shading.background_type='WORLD';sc.world.color=(.13,.13,.13)
def render(n,loc,tgt,scale,up,res):
 cam.location=loc;cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat('-Z',up).to_euler();
 if res[1]>res[0]:
  from mathutils import Quaternion
  cam.rotation_euler=(cam.rotation_euler.to_quaternion() @ Quaternion((0,0,1),1.57079632679)).to_euler()
 cam.data.ortho_scale=scale;sc.render.resolution_x=res[0];sc.render.resolution_y=res[1];sc.render.filepath=str(P/(n+'.png'));bpy.ops.render.render(write_still=True)
# View underside; camera slight tilt to show lip geometry, turn image front-down.
for o,h,n in [(old,new,'before'),(new,old,'after')]:
 o.hide_render=False;h.hide_render=True
 render(n,(4,-28,-270),(0,0,12),252,'Y',(720,1370))
# Show unchanged outside in same geometry/assembly.
ch.hide_render=False;new.hide_render=False;old.hide_render=True
render('exterior',(-185,-220,145),(0,0,20),260,'Y',(1250,780))
