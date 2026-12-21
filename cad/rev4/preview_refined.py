import bpy
from mathutils import Vector
from pathlib import Path
p=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
bpy.ops.wm.stl_import(filepath=str(p/'work/body-finished-assembly.stl'))
o=bpy.context.selected_objects[0];mat=bpy.data.materials.new('Slate');mat.diffuse_color=(.24,.27,.30,1);o.data.materials.append(mat)
for f in o.data.polygons:f.use_smooth=True
bpy.ops.object.camera_add()
c=bpy.context.object;scene=bpy.context.scene;scene.camera=c
c.data.type='ORTHO';c.data.clip_end=2000
scene.render.engine='BLENDER_WORKBENCH'
s=scene.display.shading;s.light='STUDIO';s.color_type='MATERIAL';s.show_shadows=True;s.show_cavity=True;s.cavity_type='BOTH';s.curvature_ridge_factor=1.1;s.curvature_valley_factor=.6;s.background_type='WORLD'
scene.world.color=(.12,.12,.12)
scene.render.resolution_x=1100;scene.render.resolution_y=760;scene.render.resolution_percentage=100
def render(name,pos,target,scale):
 c.location=pos;c.rotation_euler=(Vector(target)-c.location).to_track_quat('-Z','Y').to_euler();c.data.ortho_scale=scale;scene.render.filepath=str(p/'work'/name);bpy.ops.render.render(write_still=True)
render('refined-side.png',(25,-190,47),(17,-31,17),92)
render('refined-front.png',(-210,-100,65),(-100,0,21),70)
