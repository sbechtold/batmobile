import bpy,numpy as np
dg=bpy.context.evaluated_depsgraph_get()
with open('build/full86/body.raw','wb') as f:
 for o in bpy.context.scene.objects:
  if o.type!='MESH' or o.hide_render or o.name.startswith(('tire','front-tire','rim')):continue
  a=o.evaluated_get(dg)
  m=a.data
  m.calc_loop_triangles()
  v=np.array([a.matrix_world@p.co for p in m.vertices],np.float32)
  i=np.empty(3*len(m.loop_triangles),np.int32)
  m.loop_triangles.foreach_get('vertices',i)
  v[i].tofile(f)
