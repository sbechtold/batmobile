import bpy
from pathlib import Path
import math
for p in list(bpy.context.scene.objects):
 if p.name.startswith("Tire-TPU"):
  name=p.name;mat=p.data.materials[0];sign=-1 if "-1" in name else 1;front="front" in name
  bpy.data.objects.remove(p,do_unlink=True)
  bpy.ops.wm.stl_import(filepath=str(Path('out121',('V121-front-aligned.stl' if front else 'V121-rear-aligned.stl')).resolve()))
  r=bpy.context.object;r.name=name;r.data.materials.append(mat);r.rotation_euler.x=-sign*math.pi/2;r.location=(-72.12,26*sign,13) if front else (66.88,31*sign,15.125)
bpy.ops.wm.save_as_mainfile(filepath=str(Path('out121/V121.blend').resolve()),compress=True)
