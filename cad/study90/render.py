import bpy,sys
from pathlib import Path
from mathutils import Vector
P=Path(sys.argv[-1]).resolve()
sc=bpy.context.scene
cam=sc.camera
for o in sc.objects:
 if o.type=='MESH':o.hide_render=True
version=sys.argv[-2]
src=P if version=="V90" else P.parent/'m89'
bpy.ops.wm.stl_import(filepath=str(src/f'Batmobile-{version}-exterior-proof.stl'))
shell=bpy.context.object
for poly in shell.data.polygons: poly.use_smooth=True
shell.data.set_sharp_from_angle(angle=.65)
sc.display.shading.color_type='SINGLE'
sc.display.shading.single_color=(.5,.56,.64)
def view(name,target,offset,span,res):
 cam.location=Vector(target)+Vector(offset)
 cam.rotation_euler=(-Vector(offset)).to_track_quat('-Z','Y').to_euler()
 cam.data.type='ORTHO' if span else 'PERSP'
 cam.data.lens=focal
 if span:cam.data.ortho_scale=span
 sc.render.resolution_x,sc.render.resolution_y=res
 sc.render.filepath=str(P/('Batmobile-'+version+'-'+name+'.png'))
 bpy.ops.render.render(write_still=True)
sc.display.shading.show_cavity=False
sc.display.shading.cavity_type='WORLD'
sc.display.shading.light="STUDIO"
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
sc.display.shading.cavity_type='WORLD'
sc.display.shading.light="STUDIO"
sc.display.shading.cavity_valley_factor=2.2
view('hood',(-81,0,29),(-32,-13,110),43,(1200,680))
view('shoulder',(43,-42,22),(-38,-135,22),56,(1300,780))
view('deck',(77,0,31),(88,-20,115),45,(1300,840))
view('tail',(100,0,10),(130,0,6),105,(1600,525))
view('nose',(-95,0,17),(-130,0,4),44,(1200,900))
if version=='V90':
 for o in sc.objects:
  if o.name.startswith(('tire','rim','front-tire')):
   o.hide_render=False
   o.location.z-=3.5
   o.color=(.06,.07,.08,1) if 'tire' in o.name else (.2,.2,.2,1)
 shell.color=(.4,.46,.56,1)
 sc.display.shading.color_type='OBJECT'
 view('front',(-7,0,19),(-298,-310,147),0,(1800,990))
 view('rear',(9,0,20),(302,-306,140),0,(1800,990))
