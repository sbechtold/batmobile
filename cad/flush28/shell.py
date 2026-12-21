import bpy,numpy as np
from pathlib import Path
D=Path('build/m28').resolve()
bpy.ops.wm.read_factory_settings(use_empty=True)
def read(name):
 bpy.ops.wm.stl_import(filepath=str(D/name))
 return bpy.context.object
o=read('../v26-assembly.stl')
v=np.empty(len(o.data.vertices)*3,dtype=np.float32)
o.data.vertices.foreach_get('co',v)
x,y,z=v.reshape(-1,3).T
t=np.clip((x+10)/62,0,1)
a=np.clip((x+93)/16,0,1);h=np.clip((z-7)/14,0,1)
z+=5.125*(1-t*t*(3-2*t))*a*a*(3-2*a)*h*h*(3-2*h)
o.data.vertices.foreach_set('co',v);o.data.update()
for name,op in [('rails','UNION'),('pocket','DIFFERENCE')]:
 b=read(name+'.stl')
 mod=o.modifiers.new(name,'BOOLEAN');mod.object=b;mod.solver='EXACT';mod.operation=op
 bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier=mod.name)
 bpy.data.objects.remove(b,do_unlink=True)
 print(op,len(o.data.polygons),flush=True)
bpy.ops.wm.stl_export(filepath=str(D/'shell.stl'))
o.location.z=-3;bpy.context.view_layer.update()
bpy.ops.wm.stl_export(filepath=str(D/'Batmobile-V28-shell.stl'))
