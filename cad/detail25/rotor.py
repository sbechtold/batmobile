import bpy,sys,math
from pathlib import Path
D=Path(sys.argv[-1]).resolve()
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.stl_import(filepath=str(D/'v24-assembly.stl'))
o=bpy.context.object
verts=[];faces=[]
# Front compressor face. The entire annulus overlaps the old face,
# stopping before the inside wall. 24 swept blades with three wider stays.
N=24*20
def band(v,w,e=.16):
 return max(0,min(1,(w+e-abs(v))/(2*e)))
radii=[2.75]+[3.8+i*.1 for i in range(79)]
for r in radii:
 for j in range(N):
  t=j*math.tau/N
  off=(t+.021*(r-5))% (math.pi/12)
  d=min(off,math.pi/12-off)*r
  blade=band(d,.31,.135)*max(0,min(1,(r-4.35)*4,(10.1-r)*4))
  ring=max(band(r-4.43,.53),band(r-10.18,.39),.45*band(r-11.24,.27))
  stay=band(math.sin(1.5*(t+.021*(r-5)))*r/1.5,.48)*band(r-7.3,2.87)
  x=-91.84-max(1.28*blade,1.65*ring,1.52*stay)
  verts.append((x,r*math.cos(t),22.1+r*math.sin(t)))
for r in [radii[-1],radii[0]]:
 for j in range(N):
  t=j*math.tau/N
  verts.append((-88.56,r*math.cos(t),22.1+r*math.sin(t)))
for i in range(len(verts)):
 a=i//N*N+(i+1)%N
 faces.append((i,a,(a+N)%len(verts),(i+N)%len(verts)))
mesh=bpy.data.meshes.new('Compressor');mesh.from_pydata(verts,[],faces);mesh.update()
import bmesh
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
b=bpy.data.objects.new('Compressor',mesh);bpy.context.collection.objects.link(b)
mod=o.modifiers.new('Face','BOOLEAN');mod.operation='UNION';mod.solver='EXACT';mod.object=b
bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier=mod.name)
bpy.data.objects.remove(b,do_unlink=True)
print('union triangles',len(o.data.polygons),flush=True)
bpy.ops.wm.stl_export(filepath=str(D/'rotor25.stl'))
