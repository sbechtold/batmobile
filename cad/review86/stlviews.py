import bpy,sys
from pathlib import Path
from mathutils import Vector
P=Path(sys.argv[-1]).resolve()
sc=bpy.context.scene
cam=sc.camera
for o in sc.objects:
 if o.type=='MESH':o.hide_render=True
bpy.ops.wm.stl_import(filepath=str(P/'Batmobile-V86-exterior-proof.stl'))
sc.display.shading.color_type='SINGLE'
sc.display.shading.single_color=(.5,.56,.64)
def view(name,target,offset,span,res):
 cam.location=Vector(target)+Vector(offset)
 cam.rotation_euler=(-Vector(offset)).to_track_quat('-Z','Y').to_euler()
 cam.data.type='ORTHO' if span else 'PERSP'
 cam.data.lens=focal
 if span:cam.data.ortho_scale=span
 sc.render.resolution_x,sc.render.resolution_y=res
 sc.render.filepath=str(P/('Batmobile-V86-STL'+'-'+name+'.png'))
 bpy.ops.render.render(write_still=True)
sc.display.shading.show_cavity=False
sc.display.shading.cavity_type='WORLD'
sc.display.shading.curvature_ridge_factor=1
sc.display.shading.show_shadows=False
sc.render.resolution_percentage=100
if "--fast" in sys.argv:
 sc.render.resolution_percentage=45
 sc.display.render_aa="FXAA"
sc.display.shading.show_cavity=True
sc.display.shading.cavity_type='BOTH'
sc.display.shading.curvature_ridge_factor=.65
sc.display.shading.curvature_valley_factor=1.1
sc.display.shading.cavity_ridge_factor=.35
sc.display.shading.cavity_valley_factor=1.4
sc.display.matcap_ssao_distance=5
sc.display.shading.show_object_outline=False
sc.display.shading.show_specular_highlight=True
for o in sc.objects:
 if o.name=='Cylinder':o.color=(.66,.042,.022,1)
 elif o.name.startswith('Circle.013') or o.name=='Cylinder.001':o.color=(.22,.24,.27,1)
focal=68
sc.display.shading.show_cavity=True
sc.display.shading.cavity_type='BOTH'
sc.display.matcap_ssao_distance=5
sc.display.render_aa='FXAA'
view('front',(-7,0,19),(-298,-310,147),0,(1600,880))
view('rear',(9,0,20),(302,-306,140),0,(1600,880))
view('base',(0,0,20),(0,-45,-300),246,(1600,740))
