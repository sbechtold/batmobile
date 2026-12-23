import bpy
from pathlib import Path
o=next(o for o in bpy.context.scene.objects if o.name.startswith('V109-shell'))
mat=o.data.materials[0]
bpy.data.objects.remove(o,do_unlink=True)
bpy.ops.wm.stl_import(filepath=str(Path('out/V115-shell.stl').resolve()))
o=bpy.context.object;o.data.materials.append(mat);o.location.z=5;o.hide_set(True);o.hide_render=True
import math
for p in list(bpy.context.scene.objects):
 if p.name.startswith("Rim-PETG"):
  name=p.name;mat=p.data.materials[0];sign=-1 if "-1" in name else 1;front="front" in name
  bpy.data.objects.remove(p,do_unlink=True)
  bpy.ops.wm.stl_import(filepath=str(Path("out/V115-rim-x4.stl").resolve()))
  r=bpy.context.object;r.name=name;r.data.materials.append(mat);r.rotation_euler.x=-sign*math.pi/2;r.location=(-72.12,26*sign,13) if front else (66.88,31*sign,15.125)
bpy.ops.wm.save_as_mainfile(filepath=str(Path('out/V115.blend').resolve()),compress=True)
