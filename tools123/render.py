import bpy,mathutils
from pathlib import Path
s=bpy.context.scene
for kind in ['chassis','hatch']:
 old=bpy.data.objects['V113-'+kind]
 mat=old.data.materials[0]
 bpy.data.objects.remove(old,do_unlink=True)
 bpy.ops.wm.stl_import(filepath=str(Path('out/V123-'+kind+'.stl').resolve()))
 ob=bpy.context.object;ob.data.materials.append(mat);ob.location.z=5
bpy.ops.wm.save_as_mainfile(filepath=str(Path('out123/V123.blend').resolve()),compress=True)
s.render.engine='CYCLES';s.cycles.samples=10;s.cycles.use_denoising=False;s.render.resolution_percentage=100;s.render.resolution_x=1320;s.render.resolution_y=825
s.world=bpy.data.worlds.new('studio');s.world.color=(.22,.30,.40)
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.clip_end=2000
for loc,power in [((-53,-45,-61),68000),((-10,32,-65),24000)]:
 bpy.ops.object.light_add(type='AREA',location=loc);l=bpy.context.object;l.data.energy=power;l.data.size=42;l.rotation_euler=(mathutils.Vector((-27,0,5))-l.location).to_track_quat('-Z','Y').to_euler()
def shot(name,center,scale,vec):
 cam.data.ortho_scale=scale;v=mathutils.Vector(vec);cam.location=mathutils.Vector(center)+125*v;cam.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(Path('out123/V123-'+name+'.png').resolve());bpy.ops.render.render(write_still=True)
shot('installed',(-28,0,5),89,(0,-.19,-1))
for o in s.objects:
 if o.type=='MESH' and o!=ob:o.hide_render=True
ob.hide_render=True
bpy.ops.wm.stl_import(filepath=str(Path('out123/new.stl').resolve()))
ob=bpy.context.object;ob.location.z=5;ob.data.materials.append(mat)
bpy.ops.wm.stl_import(filepath=str(Path('out123/old.stl').resolve()))
old=bpy.context.object;old.location=(-36,0,5);old.data.materials.append(mat)
# Crop at the two tab roots
ob.location.x=9;old.location.x=-9
shot('tabs',(-27.24,17.55,5),35,(0,-.24,-1))
