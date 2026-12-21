"""Review the two versions using identical cameras and shading."""
import bpy,sys
from pathlib import Path
from mathutils import Vector
P=Path(sys.argv[-1]).resolve()
sc=bpy.context.scene
cam=sc.camera
sc.display.shading.color_type='SINGLE'
sc.display.shading.single_color=(.34,.41,.51)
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
view('side',(66.875,-39,26),(0,-200,0),52,(1690,990))
view('grazing',(67,-40,27),(-78,-196,47),62,(1690,990))
if 'V72' in bpy.data.filepath:
 sc.display.shading.color_type='MATERIAL'
 for name,offset in [('rear',(200,0,0)),('raised',(160,0,102)),('left',(145,-134,57)),('right',(145,134,57))]:
  view(name,(77,0,29),offset,147 if offset[1] else 122,(1400,920))
 view('top',(71,0,0),(0,0,210),120,(1400,1200))
 view('inside',(76,-27,37),(90,62,69),89,(1500,840))
 view('outside',(78,-35,36),(105,-167,42),99,(1500,840))
 view('front',(59,-21,37),(-109,-175,107),148,(1500,840))
 view('high',(69,0,29),(68,-124,200),158,(1500,840))
 view('whole',(0,0,27),(0,-225,0),251,(2200,710))
