import bpy,math
from pathlib import Path
D=Path('release/STL').resolve()
s=bpy.context.scene
for name in ['gear10','gear18']:
 bpy.data.objects.remove(bpy.data.objects[name],do_unlink=True)
def add(name,loc,ang,color):
 bpy.ops.wm.stl_import(filepath=str(D/(name+'.stl')))
 o=bpy.context.object;o.location=loc;o.rotation_euler=tuple(math.radians(x) for x in ang)
 m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);o.data.materials.append(m)
 return o

a=add('V102-compound-7T',(63.405,4.801609756705,15.125),(0,90,180),(.94,.44,.075))
b=add('V106-axle-14T',(66.88,-5.698390243295,15.125),(90,0,180),(.045,.6,.51))
for tag,y,rot in [('mount',-12.4,-90),('hub',-5.698390243295,90)]:
 o=add('V105-spring-seat',(66.88,y,15.125),(rot,0,0),(1,.7,0))
 o.name='cup-'+tag

for o in s.objects:
 if o.type=='MESH':o.hide_render=o.name.startswith('Batmobile')
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.wm.save_as_mainfile(filepath=str(Path('Batmobile-V106-assembly.blend').resolve()),compress=True)
