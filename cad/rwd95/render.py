import bpy
from pathlib import Path
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
D=Path('build/m95').resolve()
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
colors={'plate':(.17,.32,.45),'M2':(.3,.36,.41),'cap':(.05,.42,.8),'shaft':(.98,.47,.075),'gear':(.03,.62,.48),'cover':(.05,.4,.8),'battery':(.08,.11,.14),'strap-battery':(.14,.48,.56),'motor':(.96,.46,.07),'strap':(.96,.065,.038),'Tire':(.035,.043,.05),'Rim':(.24,.3,.36),'switch':(.43,.34,.5),'Batmobile':(.38,.45,.54)}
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
for p in sorted((D/'parts').glob('*.stl')):load(p)
body=load(D/'Batmobile-V95-shell.stl')
body.location.z=3
bpy.ops.object.camera_add()
cam=s.camera=bpy.context.object
s.render.resolution_percentage=100
s.display.render_aa='FXAA'
def view(name,offset,target,span,h):
 cam.location=Vector(target)+Vector(offset)
 cam.rotation_euler=(-Vector(offset)).to_track_quat('-Z','Y').to_euler()
 cam.data.type='ORTHO'
 cam.data.ortho_scale=span
 s.render.resolution_x=1800;s.render.resolution_y=h
 s.render.filepath=str(D/(name+'.png'))
 bpy.ops.render.render(write_still=True)
body.hide_render=True
view('chassis',(-90,-299,240),(0,0,14),243,940)
view('drive',(25,63,160),(54,0,15),76,1240)
body.hide_render=False
view('side',(0,-350,0),(0,0,24),246,520)
view('bottom',(0,-.01,-330),(0,0,13),250,820)
body.location.z=68
view('lift',(-90,-299,108),(0,0,57),258,1320)
body.location.z=3
view('assembled',(-114,-350,137),(0,0,23),250,870)
bpy.ops.object.select_all(action='DESELECT')
body.select_set(True);bpy.context.view_layer.objects.active=body
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.region_3d.view_distance=315
  area.spaces.active.region_3d.view_rotation=cam.rotation_euler.to_quaternion()
  area.spaces.active.region_3d.view_location=(0,0,20)
  area.spaces.active.shading.color_type='MATERIAL'
  area.spaces.active.overlay.show_overlays=False
bpy.ops.wm.save_as_mainfile(filepath=str(D/'Batmobile-V95-assembly.blend'),compress=True)
