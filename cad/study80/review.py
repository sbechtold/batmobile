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
 cam.data.lens=52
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
view("plan",(94,-40,40),(0,0,180),51,(1650,950))
if "V79" in bpy.data.filepath:
 view("previous",(80,0,29),(220,0,0),112,(1650,980))
 view("oldside",(85,-38,34),(0,-190,0),81,(1650,980))
 view("olddetail",(92,-40,42),(34,-124,39),62,(1650,980))
 view("tips",(94,-39,40),(88,-102,135),69,(1650,1080))
else:
 view("detail",(92,-40,42),(34,-124,39),62,(1650,980))
 view("reference",(77,23,31),(96,158,29),0,(1650,980))
 view('back',(80,0,29),(220,0,0),112,(1650,980))
 view('quarter',(83,-3,30),(187,-104,48),139,(1650,980))
 view('side',(85,-38,34),(0,-190,0),81,(1650,980))
 if "--fast" in sys.argv:sys.exit(0)
 view('inside',(94,-35,39),(142,108,57),72,(1650,980))
 view('top',(82,0,34),(0,0,220),151,(1560,1160))
 view('front',(63,-24,30),(-146,-119,66),142,(1650,980))
 view('tips',(94,-39,40),(88,-102,135),69,(1650,1080))
