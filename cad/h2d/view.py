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
from zipfile import ZipFile
from tempfile import TemporaryDirectory
with ZipFile('print/h2d/Aligned-STLs.zip') as z, TemporaryDirectory() as d:
    for name,rgb in [('Rim-PETG',(.58,.63,.7)),('Tire-TPU',(.034,.043,.058))]:
        file=z.extract('All-4-Wheels/'+name+'.stl',d)
        bpy.ops.wm.stl_import(filepath=file)
        color(bpy.context.object,rgb)
bpy.ops.object.camera_add()
cam=s.camera=bpy.context.object
target=Vector((0,0,8))
cam.location=target+Vector((21,-84,118))
cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO'
cam.data.ortho_scale=88
s.render.resolution_x=1240
s.render.resolution_y=1200
s.render.resolution_percentage=100
s.render.image_settings.file_format='JPEG'
s.render.image_settings.quality=95
s.render.filepath=str(Path('print/h2d/plate.jpg').resolve())
bpy.ops.render.render(write_still=True)
