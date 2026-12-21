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
def bolt(x,y,z,r,h):
    bpy.ops.mesh.primitive_cylinder_add(vertices=36,radius=r,depth=h,location=(x,y,z+h/2))
    color(bpy.context.object,(.145,.18,.22))
x=-72.12
part('split/chassis',(0,0,0),(0,0,0),(.34,.41,.50))
part('split/front-axle-76-x1',(x,-38,17),(0,0,90),(.97,.4,.045))
part('wide10/bi-cone-wide-18T',(x,5.69839,19),(90,0,0),(.02,.46,.38))
bolt(x,3.84839,26,1,3)
for y in [-13.2,13.2]:
    part('split/bearing-cap-x4',(x,y-2.6,25),(-90,0,0),(.03,.29,.77))
    for dx in [-4.1,4.1]:
        bolt(x+dx,y,31,1,8)
        bolt(x+dx,y,39,2,2)
bpy.ops.object.camera_add()
cam=s.camera=bpy.context.object
target=Vector((x,0,20))
cam.location=target+Vector((-92,-32,54))
cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
cam.data.type='ORTHO'
cam.data.ortho_scale=85
s.render.resolution_x=1550
s.render.resolution_y=1040
s.render.resolution_percentage=100
s.render.image_settings.file_format='JPEG'
s.render.image_settings.quality=94
s.render.filepath=str(Path('print/split/front-assembly.jpg').resolve())
bpy.ops.render.render(write_still=True)
