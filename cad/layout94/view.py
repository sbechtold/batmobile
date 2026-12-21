import bpy
from pathlib import Path
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
D=Path('build/m94').resolve()
s=bpy.context.scene
s.world=bpy.data.worlds.new('Studio')
s.world.color=(.045,.055,.077)
s.render.engine='BLENDER_WORKBENCH'
d=s.display.shading
d.light='STUDIO'
d.studio_light='paint.sl'
d.color_type='MATERIAL'
d.background_type='WORLD'
d.show_cavity=True
d.cavity_type='BOTH'
d.curvature_ridge_factor=.48
d.curvature_valley_factor=.8
s.view_settings.view_transform='Standard'
colors={'plate':(.17,.32,.45),'M2':(.3,.36,.41),'cap':(.05,.42,.8),'shaft':(.98,.47,.075),'gear':(.03,.62,.48),'cover':(.05,.4,.8),'battery':(.08,.11,.14),'strap-battery':(.14,.48,.56),'motor':(.96,.46,.07),'strap':(.96,.065,.038),'Tire':(.035,.043,.05),'Rim':(.24,.3,.36),'switch':(.75,.26,.94),'Batmobile':(.38,.45,.54)}
def load(path):
 bpy.ops.wm.stl_import(filepath=str(path))
 o=bpy.context.object
 k=next(c for c in colors if path.stem.startswith(c))
 mat=bpy.data.materials.get(k) or bpy.data.materials.new(k)
 mat.diffuse_color=(*colors[k],1)
 o.data.materials.append(mat)
 o.data.set_sharp_from_angle(angle=.67)
 for f in o.data.polygons:f.use_smooth=True
 return o
a=[(-87,13),(-89,16),(-99.5,19),(-99.5,27.5),(-91,27.5),(-86,20),(-55,20),(-48,25),(51,25),(56,23),(80,23),(86,28),(98,28)]
p=a+[(x,-y) for x,y in a[::-1]]
mesh=bpy.data.meshes.new('Plate outline')
mesh.from_pydata([(x,y,6.5) for x,y in p],[],[list(reversed(range(len(p))))])
obj=bpy.data.objects.new('Outline',mesh)
s.collection.objects.link(obj)
mat=bpy.data.materials.new('Footprint')
mat.diffuse_color=(.14,.22,.31,1)
mesh.materials.append(mat)
bpy.ops.object.camera_add(location=(0,0,320))
cam=s.camera=bpy.context.object
cam.rotation_euler=(0,0,0)
cam.data.type='ORTHO'
cam.data.ortho_scale=214
s.render.resolution_percentage=100
s.render.resolution_x=1800;s.render.resolution_y=855
s.display.render_aa='8'
for name,folder in [('front',D.parent/'m92/parts'),('rear',D)]:
 objects=[load(p) for p in sorted(folder.glob('*.stl')) if p.stem!='plate']
 s.render.filepath=str(D/(name+'.png'))
 bpy.ops.render.render(write_still=True)
 for o in objects:o.hide_render=True
