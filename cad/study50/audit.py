"""Render the unmodified OBJ in V50 cameras with one uniform scale."""
import bpy,sys,math
from pathlib import Path
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
source,P=map(Path,sys.argv[-2:])
sc=bpy.context.scene
cam=sc.camera
def measure(o,label):
 t=BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get())
 for z in [41,45,48,50]:
  ys=[i/10 for i in range(210,520) if t.ray_cast((135,i/10,z),(-1,0,0),83)[0] is not None]
  print(label,'Z',z,'positive fin Y range',min(ys),max(ys),'projected width',round(max(ys)-min(ys),1),flush=True)
body=bpy.data.objects['Circle_Circle.002']
measure(body,'V50')
mat=body.data.materials[0]
def render(n,loc,tgt,scale,res):
 cam.location=loc
 cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat("-Z","Y").to_euler()
 cam.data.ortho_scale=scale
 sc.render.resolution_x,sc.render.resolution_y=res
 sc.render.filepath=str(P/(n+".png"))
 bpy.ops.render.render(write_still=True)
def views(prefix):
 render(prefix+"rear",(300,0,28),(77,0,28),118,(1400,780))
 render(prefix+"angle",(244,-159,111),(74,0,25),151,(1400,850))
views("v50")
for o in sc.objects:
 if o.type=='MESH': o.hide_render=True
bpy.ops.wm.obj_import(filepath=str(source))
k=139/(2.2+1.872826)
transform=Matrix.Translation((-72.12+2.2*k,0,.006674*k)) @ Matrix.Rotation(-math.pi/2,4,'Z') @ Matrix.Scale(k,4)
parts=list(bpy.context.selected_objects)
for o in parts:
 if o.type!='MESH': continue
 o.data.transform(transform @ o.matrix_world)
 o.matrix_world=Matrix.Identity(4)
 o.data.materials.clear()
 o.data.materials.append(mat)
bpy.context.view_layer.update()
measure(max(parts,key=lambda o:max(v.co.x for v in o.data.vertices)),'OBJ')
views("obj")
