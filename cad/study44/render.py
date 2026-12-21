"""Render private OBJ using study43 cameras. Blender 4.x."""
import bpy,sys,math
from pathlib import Path
from mathutils import Vector,Matrix
source,P=map(lambda s:Path(s).resolve(),sys.argv[-2:])
P.mkdir(exist_ok=True,parents=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.obj_import(filepath=str(source))
meshes=[o for o in bpy.context.scene.objects if o.type=='MESH']
print('Imported',len(meshes),sum(len(o.data.vertices) for o in meshes),sum(len(o.data.polygons) for o in meshes),flush=True)
k=139/(2.2+1.872826)
transform=Matrix.Translation((-72.12+2.2*k,0,.006674*k)) @ Matrix.Rotation(-math.pi/2,4,'Z') @ Matrix.Scale(k,4)
m=bpy.data.materials.new('Graphite')
m.diffuse_color=(.18,.21,.25,1)
import numpy as np
def ramp(u):
 u=np.clip(u,0,1)
 return u*u*(3-2*u)
for o in meshes:
 if o.name.startswith('Cylinder.003'):
  bpy.data.objects.remove(o,do_unlink=True)
  continue
 o.data.transform(transform @ o.matrix_world)
 o.matrix_world=Matrix.Identity(4)
 # Split long edges only near the roof junction.
 if o.name.startswith(('Circle_Circle','Circle.007','Circle.011','Circle.016','Circle.009')):
  import bmesh
  bm=bmesh.new()
  bm.from_mesh(o.data)
  for i in range(5):
   edges=[e for e in bm.edges if e.calc_length()>1.0 and any(-37<v.co.x<70 and abs(v.co.y)<30 and v.co.z>26 for v in e.verts)]
   if not edges: break
   bmesh.ops.subdivide_edges(bm,edges=edges,cuts=1,use_grid_fill=True)
  bm.to_mesh(o.data)
  bm.free()
 o.data.materials.clear()
 o.data.materials.append(m)
 v=np.empty(len(o.data.vertices)*3,'f')
 o.data.vertices.foreach_get('co',v)
 x,y,z=v.reshape(-1,3).T
 # Recess only the original canopy beneath the new surface.
 edge=27.6-6*ramp((x-25)/27)
 w=ramp((x+33-.012*y*y)/12)*ramp((65-x)/23)*ramp((edge-abs(y))/5.6)
 z-=ramp((w-.23)/.46)*ramp((z-21)/9)*14
 # Reduce front overhang by 6 mm without moving axle centers.
 x+=6*ramp((-x-87)/32)
 o.data.vertices.foreach_set('co',v)
 o.data.update()
p=np.load(P/'canopy.npz')
mesh=bpy.data.meshes.new('V43 cockpit')
mesh.from_pydata(p['verts'].tolist(),[],p['faces'].tolist())
mesh.materials.append(m)
mesh.polygons.foreach_set('use_smooth',np.ones(len(mesh.polygons),bool))
mesh.update()
obj=bpy.data.objects.new('V43 windshield roof and scoop',mesh)
bpy.context.collection.objects.link(obj)
for x,track,z,tire in [(-72.12,26,13,'front-tire'),(66.88,31,15.125,'tire')]:
 for sign in [-1,1]:
  for name,col in [('rim',(.34,.36,.38)),(tire,(.043,.048,.057))]:
   bpy.ops.wm.stl_import(filepath=str(Path('build/m43')/(name+'.stl')))
   o=bpy.context.selected_objects[0]
   o.location=(x,sign*track,z)
   o.rotation_euler.x=-math.pi/2*sign
   mat=m.copy()
   mat.diffuse_color=(*col,1)
   o.data.materials.append(mat)
sc=bpy.context.scene;bpy.ops.object.camera_add();cam=bpy.context.object;sc.camera=cam;cam.data.type='ORTHO'
sc.world=bpy.data.worlds.new("Studio")
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL';sc.display.shading.show_cavity=True;sc.display.shading.cavity_type="WORLD";sc.display.shading.curvature_ridge_factor=.65;sc.display.shading.curvature_valley_factor=.65;sc.display.shading.background_type='WORLD';sc.world.color=(.12,.12,.12);sc.render.resolution_percentage=100
sc.display.shading.studio_light='paint.sl';sc.display.shading.cavity_type='BOTH';sc.display.shading.curvature_ridge_factor=.35;sc.display.shading.curvature_valley_factor=.42
def render(n,loc,tgt,scale,res):
 cam.location=loc;cam.rotation_euler=(Vector(tgt)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale;sc.render.resolution_x=res[0];sc.render.resolution_y=res[1];sc.render.filepath=str(P/(n+'.png'));bpy.ops.render.render(write_still=True)
sc.render.image_settings.file_format='PNG'
sc.display.render_aa='8'
render('side',(-1,-300,29),(-1,0,29),250,(1720,455))
render('rear',(211,-207,114),(25,0,22),212,(1400,800))
render('front',(-250,-204,132),(-4,0,22),242,(1452,820))
render('high',(-192,-119,195),(-51,0,19),150,(1450,1030))
render('top',(0,0,325),(0,0,0),248,(1550,685))
bpy.context.scene.unit_settings.system='METRIC'
bpy.context.scene.unit_settings.scale_length=.001
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V44-study.blend'),compress=True)
