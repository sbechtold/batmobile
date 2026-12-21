"""Review the outer wall from forward of the axle, with the tire visible."""
import bpy,sys
from pathlib import Path
from mathutils import Vector
sc=bpy.context.scene
sc.display.shading.color_type='OBJECT'
for ob in sc.objects:
 if ob.type=='MESH':
  ob.color=(.029,.032,.04,1) if 'tire' in ob.name.lower() else (.27,.33,.42,1)
cam=sc.camera
cam.data.type='PERSP'
cam.data.lens=54
sc.display.shading.show_cavity=False
sc.display.shading.show_shadows=True
def render(target,offset,name):
 cam.location=Vector(target)+Vector(offset)
 cam.rotation_euler=(-Vector(offset)).to_track_quat('-Z','Y').to_euler()
 sc.render.resolution_x,sc.render.resolution_y=1800,1000
 sc.render.filepath=str(Path(sys.argv[-1]).resolve()/(Path(bpy.data.filepath).stem[:13]+'-'+name+'.png'))
 bpy.ops.render.render(write_still=True)
render((60,-34,27),(-144,-93,59),'reference')
if 'V73' in bpy.data.filepath:
 render((-8,0,23),(-311,-213,126),'car')
