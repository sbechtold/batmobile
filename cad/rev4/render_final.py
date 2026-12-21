import bpy, math
from mathutils import Vector
from pathlib import Path
P=Path(__file__).resolve().parent;F=P/'final';W=P/'work'
bpy.ops.wm.open_mainfile(filepath=str(P.parent/'rev4-input'/'batmobile-v3-exterior.blend'))
scene=bpy.context.scene
for c in bpy.data.collections:
 if c.name in ['SUBDIVISION BODY CONTROL CAGES','DETAIL GEOMETRY','BOOLEAN CUTTERS (hidden)']:
  c.hide_render=True;c.hide_viewport=True
# Keep original archived and editable, separate manufactured parts.
col=bpy.data.collections.new('PRINTABLE REVISION 3 — assembly coordinates mm');scene.collection.children.link(col)
def mat(name,color,metal=0,rough=.45):
 m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
 s=m.node_tree.nodes.get('Principled BSDF');s.inputs['Base Color'].default_value=(*color,1);s.inputs['Metallic'].default_value=metal;s.inputs['Roughness'].default_value=rough
 return m
bodymat=mat('Printed black shell',(.12,.15,.19),.25,.36)
chmat=mat('Charcoal chassis',(.30,.33,.37),.1,.48)
traymat=mat('Removable motor bracket',(.24,.44,.55),.12,.4)
brass=mat('Brass insert preview',(.65,.38,.09),.75,.32)
steel=mat('Steel axle / screw preview',(.42,.46,.51),.7,.26)
def attach(o,name,ma):
 o.name=name
 for c in list(o.users_collection):c.objects.unlink(o)
 col.objects.link(o);o.data.materials.clear();o.data.materials.append(ma)
 return o
def load(path,name,ma):
 bpy.ops.object.select_all(action='DESELECT')
 if hasattr(bpy.ops.wm,'stl_import'):bpy.ops.wm.stl_import(filepath=str(path))
 else:bpy.ops.import_mesh.stl(filepath=str(path))
 o=bpy.context.selected_objects[0];attach(o,name,ma)
 for p in o.data.polygons:p.use_smooth=(name=='Printable hollow shell')
 return o
body=load(W/'body-finished-assembly.stl','Printable hollow shell',bodymat)
chassis=load(W/'batmobile-v3-chassis-assembly.stl','Printable chassis',chmat)
tray=load(W/'batmobile-v3-motor-mount-assembly.stl','Removable motor bracket',traymat)
def cyl(name,loc,r,d,axis,ma):
 bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=r,depth=d,location=loc)
 o=attach(bpy.context.object,name,ma)
 if axis=='Y':o.rotation_euler.x=math.pi/2
 for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
 return o
ax=[]
for x,z,L in [(-72.12,10,76),(66.88,15.125,94)]:
 ax.append(cyl('Axle reference Ø4.8', (x,0,z),2.4,L,'Y',steel))
# Wheel geometry was already included in the approved Blender file.
hw=[]
for x in (-95,91):
 for y in (-23,23):
  i=cyl('Heat-set insert reference Ø3.6 × 3', (x,y,8),1.8,3,'Z',brass)
  screw=cyl('M2×6 screw shaft preview',(x,y,8.1),1,6,'Z',steel)
  hd=cyl('M2 screw head preview',(x,y,4.0),2,2,'Z',steel)
  hw.append((i,screw,hd))
# keep hardware previews separate, display only in exploded (solid placeholders)
for i,s,h in hw:
 for o in (i,s,h):o.hide_render=True;o.hide_set(True)
scene.render.engine='BLENDER_WORKBENCH'; scene.display.shading.light='STUDIO'; scene.display.shading.studiolight_rotate_z=.45; scene.display.shading.color_type='MATERIAL'; scene.display.shading.show_shadows=True; scene.display.shading.show_cavity=True; scene.display.shading.cavity_type='WORLD'; scene.display.shading.curvature_ridge_factor=1.0; scene.display.shading.curvature_valley_factor=.7; scene.display.shading.show_specular_highlight=True; scene.display.shading.background_type='WORLD'
scene.render.resolution_x=1250;scene.render.resolution_y=850;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGB'
cam=scene.camera
def render(name,pos,target,scale):
 cam.location=pos;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale;scene.render.filepath=str(F/name);bpy.ops.render.render(write_still=True)
# save assembled model before exploding, with original hidden and editable.
scene['revision']='3 approved exterior converted to print assembly';scene['shell_mating_plane_mm']=6.5
scene['manufacturing_notes']='See PRINT-AND-ASSEMBLY.md; hardware proxies and original source cages not printable as part of finished assembly.'
for o in scene.objects:o.select_set(False)
body.select_set(True);bpy.context.view_layer.objects.active=body
cam.location=(-320,-340,225);cam.rotation_euler=(Vector((0,0,23))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=285
bpy.ops.wm.save_as_mainfile(filepath=str(F/'batmobile-v3-functional.blend'))
render('batmobile-v3-assembled.png',(-320,-340,225),(0,0,25),285)
body.location.z+=70;tray.location.z+=15
for i,s,h in hw:
 i.hide_render=False;i.hide_set(False);i.location.z+=58
 s.hide_render=False;s.hide_set(False);s.location.z+=18
 h.hide_render=False;h.hide_set(False);h.location.z+=18
render('batmobile-v3-exploded.png',(-280,-370,250),(0,0,63),295)
# display underside of shell alone, rotated 180 around X around its z=6.5 plane.
for o in [chassis,tray,*ax,*[v for a in hw for v in a]]:o.hide_render=True
for c in bpy.data.collections:
 if c.name=='LEGO WHEEL PROXIES':c.hide_render=True
body.rotation_euler.x=math.pi;body.location.z=58
render('batmobile-v3-shell-interior.png',(-230,-310,260),(0,0,31),270)
