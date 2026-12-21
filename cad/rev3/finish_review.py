import bpy, math, json
from mathutils import Vector
from pathlib import Path
P=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(P/'batmobile-v3-exterior.blend'))
scene=bpy.context.scene
# Packed physical movie-car photo guides, aligned to the same mm coordinate system.
ref=bpy.data.collections.new('STUDIO PHOTO REFERENCES — original car');scene.collection.children.link(ref)
for name,fn,loc,rot,size in [
 ('SIDE museum photo','photo-side-crop.png',(0,64,26),(math.pi/2,0,0),235*903/889),
 ('FRONT museum photo (perspective)','photo-front-crop.png',(129,0,26),(math.pi/2,0,math.pi/2),94*784/759)]:
 im=bpy.data.images.load(str(P/fn));im.pack();o=bpy.data.objects.new(name,None)
 o.empty_display_type='IMAGE';o.data=im;o.empty_display_size=size;o.location=loc;o.rotation_euler=rot;o.color[3]=.45;o.hide_render=True;o.show_empty_image_perspective=False;ref.objects.link(o);o.hide_set(True)
# Categorize editable cages, accessories, wheel proxies, hidden cutters and studio.
cols={}
for n in ['SUBDIVISION BODY CONTROL CAGES','DETAIL GEOMETRY','LEGO WHEEL PROXIES','BOOLEAN CUTTERS (hidden)','STUDIO CAMERAS AND LIGHTS']:
 c=bpy.data.collections.new(n);scene.collection.children.link(c);cols[n]=c
main_prefix=['Left traced','Right traced','Low central hood','Recessed turbine bellmouth','Low wraparound','Raised rear cockpit','Scalloped batwing fin','Projecting split front bumper']
for o in list(scene.objects):
 if o.type=='EMPTY':continue
 if o.type in ['LIGHT','CAMERA'] or o.name.startswith('Plane'):name='STUDIO CAMERAS AND LIGHTS'
 elif 'cutter' in o.name.lower() or 'cutting volume' in o.name.lower():name='BOOLEAN CUTTERS (hidden)'
 elif any(o.name.startswith(a) for a in ['LEGO tire','Black wheel','Wheel rim','Wheel center']):name='LEGO WHEEL PROXIES'
 elif any(o.name.startswith(a) for a in main_prefix):name='SUBDIVISION BODY CONTROL CAGES'
 else:name='DETAIL GEOMETRY'
 for c in list(o.users_collection):c.objects.unlink(o)
 cols[name].objects.link(o)
 if name=='BOOLEAN CUTTERS (hidden)':o.hide_render=True;o.hide_set(True)
# Add hood rear wheel cutters from fenders; current preview remains non-printable and not mechanical proof.
hood=next(o for o in scene.objects if o.name.startswith('Low central hood'))
wc=[o for o in cols['BOOLEAN CUTTERS (hidden)'].objects if o.name.startswith('Wheel arch envelope cutter') and o.location.x>0]
for tool in wc:
 md=hood.modifiers.new('Rear wheel clearance (central shell)','BOOLEAN');md.operation='DIFFERENCE';md.solver='EXACT';md.object=tool
scene.unit_settings.system='METRIC';scene.unit_settings.scale_length=.001
# View ready to inspect: user can enable reference collections and choose orthographic views.
cam=scene.camera
for screen in bpy.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   reg=area.spaces.active.region_3d;reg.view_location=(0,0,24);reg.view_distance=315;reg.view_rotation=cam.rotation_euler.to_quaternion();reg.view_perspective='ORTHO'
for o in scene.objects:o.select_set(False)
bpy.context.view_layer.objects.active=hood
# Verify evaluated geometry exists and record dimensions of visible review geometry.
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
bounds=[];count=0;sub_count=0
for name in ['SUBDIVISION BODY CONTROL CAGES','DETAIL GEOMETRY','LEGO WHEEL PROXIES']:
 for o in cols[name].objects:
  if o.type not in ['MESH','CURVE']:continue
  e=o.evaluated_get(dg)
  for co in e.bound_box:bounds.append(tuple(e.matrix_world@Vector(co)))
  count+=1
  if any(m.type=='SUBSURF' for m in o.modifiers):sub_count+=1
mins=[min(v[i] for v in bounds) for i in range(3)];maxs=[max(v[i] for v in bounds) for i in range(3)]
d={'evaluated_geometry_objects':count,'objects_with_editable_subdivision':sub_count,'bounds_mm':[round(maxs[i]-mins[i],2) for i in range(3)],'wheelbase_mm':scene['wheelbase'],'front_wheel_od':scene['front_wheel_od'],'rear_wheel_od':scene['rear_wheel_od'],'status':'Design review only; not a watertight unified printable shell or validated drivetrain.'}
(P/'review-validation.json').write_text(json.dumps(d,indent=2))
print(d)
bpy.ops.wm.save_as_mainfile(filepath=str(P/'batmobile-v3-exterior.blend'))
