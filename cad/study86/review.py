"""Inspect the rear wheel arch."""
import bpy,sys
from pathlib import Path
from mathutils import Vector
P=Path(sys.argv[-1]).resolve()
sc=bpy.context.scene
cam=sc.camera
sc.display.shading.color_type='OBJECT'
sc.display.shading.single_color=(.34,.41,.51)
for o in sc.objects:
 o.color=(.045,.055,.07,1) if o.name.startswith(('tire','front-tire')) else (.15,.17,.20,1) if o.name.startswith('rim') else (.34,.41,.51,1)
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
focal=80
view("body",(0,-20,29),(0,-280,15),246,(1850,600))
view("arch",(67,-42,21),(0,-140,0),69,(1500,940))
view("shoulder",(65,-43,26),(-90,-98,39),0,(1500,940))
view("quarter",(72,38,24),(104,120,44),0,(1500,940))
for o in sc.objects:
 if o.name.startswith(('rim','tire','front-tire')):o.hide_render=True
for o in sc.objects:
 if o.type=='MESH' and o.name!='Circle_Circle.002':o.hide_render=True
view("bare",(67,-43,21),(0,-141,0),69,(1500,940))
view('rear',(68,42,22),(90,102,31),0,(1500,940))
view('front',(66,42,25),(-100,108,36),0,(1500,940))
