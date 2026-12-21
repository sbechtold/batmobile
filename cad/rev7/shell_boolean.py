import bpy,math
from pathlib import Path
P=Path(__file__).resolve().parent;F=P/'out'
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
bpy.ops.wm.stl_import(filepath=str(P.parent/'rev5/out/batmobile-drive-clearance-body-v4-assembly.stl'))
body=bpy.context.selected_objects[0]
cutters=[]
def cut(x,y,r,zhi):
 bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=zhi-5.7,location=(x,y,(zhi+5.7)/2));cutters.append(bpy.context.object)
for x in [-39,-15]:
 for y in [-14,20]:cut(x,y,4.65,18.2)
for x in [6,38]:
 for y in [-17.1,17.1]:cut(x,y,4.65,15.7)
for x in [-63.3,-52.2]:
 for y in [-10.8016097567,1.1983902433]:cut(x,y,3.95,12.7)
bpy.ops.object.select_all(action='DESELECT')
for o in cutters:o.select_set(True)
bpy.context.view_layer.objects.active=cutters[0];bpy.ops.object.join();tool=bpy.context.object
bpy.ops.object.select_all(action='DESELECT');body.select_set(True);bpy.context.view_layer.objects.active=body
mod=body.modifiers.new('Full column clearances','BOOLEAN');mod.operation='DIFFERENCE';mod.solver='EXACT';mod.object=tool
bpy.ops.object.modifier_apply(modifier=mod.name);bpy.data.objects.remove(tool,do_unlink=True)
# discard isolated tiny fragments, if any, using bmesh connected components largest.
import bmesh
bm=bmesh.new();bm.from_mesh(body.data)
seen=set();groups=[]
for vv in bm.verts:
 if vv in seen:continue
 group=[];stack=[vv];seen.add(vv)
 while stack:
  a=stack.pop();group.append(a)
  for e in a.link_edges:
   b=e.other_vert(a)
   if b not in seen:seen.add(b);stack.append(b)
 groups.append(group)
groups.sort(key=len,reverse=True)
print('body connected vertex components', [len(g) for g in groups[:12]],flush=True)
for g in groups[1:]:bmesh.ops.delete(bm,geom=g,context='VERTS')
# triangulate and normals
bmesh.ops.triangulate(bm,faces=list(bm.faces));bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(body.data);bm.free()
bpy.ops.wm.stl_export(filepath=str(F/'batmobile-drive-clearance-body-v6-bool-assembly.stl'),export_selected_objects=True)
zmin=min((body.matrix_world@v.co).z for v in body.data.vertices);body.location.z-=zmin
bpy.ops.wm.stl_export(filepath=str(F/'batmobile-drive-clearance-body-v6-bool.stl'),export_selected_objects=True)
