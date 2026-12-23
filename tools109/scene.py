from pathlib import Path
import bpy
for part,ver in [('shell',108),('chassis',107)]:
 o=next(o for o in bpy.context.scene.objects if o.name.startswith('V%d-'%ver+part))
 mat=o.data.materials[0]
 bpy.data.objects.remove(o,do_unlink=True)
 bpy.ops.wm.stl_import(filepath=str(Path('out/V109-'+part+'.stl').resolve()))
 o=bpy.context.object;o.data.materials.append(mat);o.location.z=5;o.hide_set(part=='shell');o.hide_render=part=='shell'
bpy.ops.wm.save_as_mainfile(filepath=str(Path('out/V109.blend').resolve()),compress=True)
