"""Exploded view from the print meshes. Fasteners show nominal envelopes."""
import bpy,math
from mathutils import Vector
from pathlib import Path
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.world=bpy.data.worlds.new('Studio')
s.world.color=(.78,.825,.88)
s.render.engine='BLENDER_WORKBENCH'
d=s.display.shading
d.light='STUDIO'
d.studio_light='paint.sl'
d.color_type='MATERIAL'
d.background_type='WORLD'
d.show_cavity=True
d.cavity_type='BOTH'
d.curvature_ridge_factor=.45
d.curvature_valley_factor=.65
s.view_settings.view_transform='Standard'
def color(obj,rgb):
    m=bpy.data.materials.new('part')
    m.diffuse_color=(*rgb,1)
    obj.data.materials.append(m)
def part(path,loc,rot,rgb):
    bpy.ops.wm.stl_import(filepath=str(Path('print',path+'.stl').resolve()))
    o=bpy.context.object
    o.location=loc
    o.rotation_euler=tuple(map(math.radians,rot))
    color(o,rgb)
# Both pairs are shown at the same scale, teeth facing the viewer.
for x,pinion,ring,col in [(-17,'pinion/compound-gear-10T','hex-b/front-bicone-x1',(.25,.33,.44)),(17,'wide10/compound-wide-10T','wide10/bi-cone-wide-18T',(.025,.45,.39))]:
    part(pinion,(x-7.6,2,1),(180,0,0),col)
    part(ring,(x+7.6,2,-7),(0,0,0),col)
def label(txt,x,y,size):
    bpy.ops.object.text_add(location=(x,y,12))
    ob=bpy.context.object
    ob.rotation_euler.x=math.radians(17)
    ob.data.body=txt
    ob.data.size=size
    ob.data.align_x='CENTER'
    color(ob,(.025,.05,.09))
label('Previous   /   10 + 18 teeth',-17,7.2,1.85)
label('Wide tips   /   10 + 18 teeth',17,7.2,1.85)
bpy.ops.object.camera_add()
cam=s.camera=bpy.context.object
cam.location=Vector((0,-30,100))
cam.rotation_euler=(-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO'
cam.data.ortho_scale=68
s.render.resolution_x=1700
s.render.resolution_y=680
s.render.resolution_percentage=100
s.render.image_settings.file_format='JPEG'
s.render.image_settings.quality=94
s.render.filepath=str(Path('print/wide10/comparison.jpg').resolve())
bpy.ops.render.render(write_still=True)
