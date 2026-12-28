import bpy, numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent/'data';p.mkdir(exist_ok=True)
for o in bpy.data.objects:
 if o.type!='MESH' or len(o.data.vertices)>500000:continue
 v=np.array([tuple(o.matrix_world @ a.co) for a in o.data.vertices])
 if v[:,0].max()<40:continue
 print(o.name,v.min(0).round(2),v.max(0).round(2))
 o.data.calc_loop_triangles()
 np.savez(p/(o.name+'.npz'),v=v-[66.88,0,15.125],f=np.array([tuple(t.vertices) for t in o.data.loop_triangles]))
