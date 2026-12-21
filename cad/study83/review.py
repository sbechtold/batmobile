"""Inspect the mirrored fin assembly."""
import bpy,sys
from pathlib import Path
from mathutils import Vector
P=Path(sys.argv[-1]).resolve()
sc=bpy.context.scene
cam=sc.camera
sc.display.shading.color_type='SINGLE'
sc.display.shading.single_color=(.34,.41,.51)
sc.display.shading.light="STUDIO"
sc.display.shading.studio_light="paint.sl"
sc.display.shading.show_cavity=False
sc.display.shading.show_shadows=False
def view(name,target,offset,span,res):
 cam.location=Vector(target)+Vector(offset)
 cam.rotation_euler=(-Vector(offset)).to_track_quat('-Z','Y').to_euler()
 cam.data.type='ORTHO' if span else 'PERSP'
 cam.data.lens=focal
 if span:cam.data.ortho_scale=span
 sc.render.resolution_x,sc.render.resolution_y=res
 sc.render.filepath=str(P/(Path(bpy.data.filepath).stem[:13]+'-'+name+'.png'))
 bpy.ops.render.render(write_still=True)
sc.display.shading.show_cavity=False
sc.display.shading.cavity_type='WORLD'
sc.display.shading.curvature_ridge_factor=1
sc.display.shading.show_shadows=False
sc.render.resolution_percentage=100
if "--fast" in sys.argv:
 sc.render.resolution_percentage=45
 sc.display.render_aa="FXAA"
for o in sc.objects:
 if o.name.startswith(('rim','tire','front-tire')):o.hide_render=True
def shot(tag,target,offset,lens,size):
 global focal
 focal=lens
 view(tag,target,offset,0,size)
shot('stern',(83,0,25),(139,0,52),41,(1500,900))
shot('sweep',(73,19,30),(126,146,46),46,(1650,870))
if "V83" in bpy.data.filepath:
 shot("lower",(96,38,31),(85,110,-14),148,(1500,900))
if "V8" in bpy.data.filepath:
 view('plan',(83,0,34),(0,0,220),151,(1560,1160))
 view('profile',(87,-38,39),(0,-190,0),69,(1650,980))
 view('rear',(80,0,29),(220,0,0),112,(1650,980))
 shot("detail",(94,37,41),(86,147,27),115,(1600,1000))
