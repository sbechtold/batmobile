import bpy,numpy as np
from pathlib import Path
objs=[o for o in bpy.context.scene.objects if o.type=='MESH']
assert len(objs)==57
shell=next(o for o in objs if o.name.startswith('Batmobile'))
assert tuple(shell.location)==(0,0,3)
src=np.fromfile('build/m91/Batmobile-V91-exterior-proof.stl','3f4,(3,3)f4,u2',offset=84)['f1']
v=np.empty(len(shell.data.vertices)*3,'f')
shell.data.vertices.foreach_get('co',v)
f=np.empty(len(shell.data.loops),'i')
shell.data.loops.foreach_get('vertex_index',f)
assert np.array_equal(v.reshape(-1,3)[f].reshape(-1,3,3),src)
print('Reopened study, 57 meshes. All V91 local triangle coordinates unchanged.')
