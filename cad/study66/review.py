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
view('return',(91,-36,32),(144,-156,76),71,(1400,870))
view('lead',(51,-32,36),(-130,-200,87),80,(1400,870))
if 'V66' in bpy.data.filepath:
 sc.display.shading.color_type='MATERIAL'
 view('rear',(84,0,28),(205,0,0),116,(2048,1220))
 view('left',(76,-3,27),(189,-112,55),149,(1600,1060))
 view('right',(76,3,27),(189,112,55),149,(1600,1060))
 view('raised',(82,0,30),(155,0,95),140,(1600,1060))
 view('low',(86,0,27),(206,0,-13),126,(1600,1060))
 view('whole',(25,0,23),(292,-267,149),0,(1820,1080))
 view('top',(71,0,0),(0,0,210),118,(1380,1220))
