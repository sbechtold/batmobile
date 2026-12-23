import bpy
from pathlib import Path
o=next(o for o in bpy.context.scene.objects if o.name.startswith('V115-shell'))
mat=o.data.materials[0]
bpy.data.objects.remove(o,do_unlink=True)
bpy.ops.wm.stl_import(filepath=str(Path('out/V116-shell.stl').resolve()))
o=bpy.context.object;o.data.materials.append(mat);o.location.z=5;o.hide_set(True);o.hide_render=True
bpy.ops.wm.save_as_mainfile(filepath=str(Path('out/V116.blend').resolve()),compress=True)
