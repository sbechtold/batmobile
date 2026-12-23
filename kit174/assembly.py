import bpy as b,numpy as np
from pathlib import Path
from mathutils import Vector
s=b.context.scene
for old,new in [('V123-chassis','V160-chassis'),('V116-shell','V174-shell')]:
 o=b.data.objects[old];mat=o.data.materials[0];b.data.objects.remove(o,do_unlink=True)
 b.ops.wm.stl_import(filepath=str(Path('out/'+new+'.stl').resolve()))
 o=b.context.object;o.location.z=5;o.data.materials.append(mat)
 if new.startswith('V174'):o.hide_set(True);o.hide_render=True
for o in s.objects:
 if o.name.startswith('M2-body-95'):
  center=sum((o.matrix_world@Vector(q) for q in o.bound_box),Vector())/8
  print(o.name,center)
  assert abs(center.x+95)<.01 and abs(abs(center.y)-23)<.01
  o.location.x+=12.5;o.location.y-=np.sign(center.y)*15.75;o.name=o.name.replace('-95','-82.5')
b.context.view_layer.update()
data={}
for o in s.objects:
 if o.type!='MESH' or o.name.startswith(('V174','V160')):continue
 m=o.data;m.calc_loop_triangles()
 v=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',v)
 f=np.empty(len(m.loop_triangles)*3,'i');m.loop_triangles.foreach_get('vertices',f)
 w=np.array(o.matrix_world);v=v.reshape(-1,3)@w[:3,:3].T+w[:3,3]
 data[o.name]=v[f.reshape(-1,3)]
 print(o.name,v.min(0).round(3),v.max(0).round(3))
np.savez('out/assembly174.npz',**data)
b.ops.outliner.orphans_purge(do_recursive=True)
b.ops.wm.save_as_mainfile(filepath=str(Path('out/Assembly174.blend').resolve()),compress=True)
