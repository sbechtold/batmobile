"""Run in Blender 4.3.2. Join both fin-root webs to the V22 assembly."""
import bpy,sys,math
from pathlib import Path
D=Path(sys.argv[-1]).resolve()
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.stl_import(filepath=str(D/'batmobile-body-v22-refined-hood-assembly.stl'))
o=bpy.context.object
verts=[];faces=[]
def interp(x,points):
 for (a,b),(c,d) in zip(points,points[1:]):
  if x<=c:return b+(d-b)*(x-a)/(c-a)
 return points[-1][1]
for sign in [1,-1]:
 first=len(verts);n=18
 for i in range(93):
  x=43.25+i*.5
  top=interp(x,[(43,35.35),(46,35.7),(55,35.24),(65,34.38),(75,33.05),(80,32.15),(85,31.14),(89.5,29.25)])
  floor=interp(x,[(43,33),(48,31.87),(55,30.7),(61,29.2),(64,23.0),(69,22.8),(75,23.5),(83,25.0),(90,26)])
  loop=[]
  for j in range(n-1):
   y=21.5+j*.275
   z=top+.22*(y-23.5)**2-.045*(y-23.5)
   loop.append((x,sign*y,z))
  loop.extend([(x,sign*25.9,floor),(x,sign*21.5,floor)])
  k=len(verts);verts.extend(loop);m=len(loop)
  if i==0:faces.append(tuple(range(k,k+m)))
  if i:
   for j in range(m):
    a=k+j;b=k+(j+1)%m;faces.append((a-m,a,b,b-m))
  if i==92:faces.append(tuple(reversed(range(k,k+m))))
mesh=bpy.data.meshes.new('Webs');mesh.from_pydata(verts,[],faces);mesh.update()
import bmesh
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
b=bpy.data.objects.new('Webs',mesh);bpy.context.collection.objects.link(b)
mod=o.modifiers.new('Bridge','BOOLEAN');mod.operation='UNION';mod.solver='EXACT';mod.object=b
bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier=mod.name)
bpy.data.objects.remove(b,do_unlink=True)
print('union triangles',len(o.data.polygons),flush=True)
bpy.ops.wm.stl_export(filepath=str(D/'joined.stl'))
