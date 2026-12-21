"""Render the actual CAD geometry with modeled preview detailing, no image-generation.
Run from workspace: blender -b -t 8 --python rev2/render_v2.py
"""
import bpy, math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
p=Path.cwd()/'rev2'
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
def material(name,col,metal=0,rough=.4):
    m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*col,1);bs.inputs['Metallic'].default_value=metal;bs.inputs['Roughness'].default_value=rough
    return m
black=material('Satin black shell',(.018,.020,.025),.42,.31)
glass=material('Smoked windows',(.013,.023,.033),.45,.14)
rubber=material('Black rubber',(.016,.017,.018),.0,.76)
rim=material('Dark graphite wheel',(.048,.052,.057),.68,.35)
metal=material('Dark brushed machinery',(.22,.23,.25),.8,.38)
engine=material('Turbine fins',(.065,.068,.074),.75,.34)
dark=material('Recess',(.004,.004,.005),.15,.62)
amber=material('Warm headlamp',(.54,.35,.10),.30,.27)
red=material('Tail lens',(.27,.015,.013),.36,.23)
edge=material('Black trim/seam',(.006,.007,.009),.3,.4)
def imp(n,m,smooth=True):
    try:bpy.ops.wm.stl_import(filepath=str(p/(n+'.stl')))
    except:bpy.ops.import_mesh.stl(filepath=str(p/(n+'.stl')))
    o=bpy.context.object;o.name=n;o.data.materials.append(m)
    if smooth:
        for f in o.data.polygons:f.use_smooth=True
    return o
body=imp('shell',black);can=imp('canopy',black);fins=[imp(n,black) for n in ['fin_left','fin_right']]
def prim_cyl(name,r,d,loc,mat,axis='Y',bevel=.1):
    rotation={'Y':(math.pi/2,0,0),'X':(0,math.pi/2,0),'Z':(0,0,0)}[axis]
    bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=r,depth=d,location=loc,rotation=rotation)
    o=bpy.context.object;o.name=name;o.data.materials.append(mat)
    if bevel:
        mod=o.modifiers.new('Radius','BEVEL');mod.width=bevel;mod.segments=3
        mod=o.modifiers.new('Normals','WEIGHTED_NORMAL')
    return o
def sphere(name,loc,scale,mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,location=loc);o=bpy.context.object;o.name=name;o.scale=scale;o.data.materials.append(mat)
    for f in o.data.polygons:f.use_smooth=True
    return o
def torus(name,loc,R,r,mat,axis='X'):
    bpy.ops.mesh.primitive_torus_add(major_segments=96,minor_segments=20,location=loc,major_radius=R,minor_radius=r,rotation=(0,math.pi/2,0) if axis=='X' else (math.pi/2,0,0))
    o=bpy.context.object;o.name=name;o.data.materials.append(mat)
    for f in o.data.polygons:f.use_smooth=True
    return o
def cone(name,r1,r2,d,loc,mat,direction=1):
    bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=r1,radius2=r2,depth=d,location=loc,rotation=(0,direction*math.pi/2,0))
    o=bpy.context.object;o.name=name;o.data.materials.append(mat)
    for f in o.data.polygons:f.use_smooth=True
    return o
def mesh(name,verts,faces,mat,smooth=False):
    m=bpy.data.meshes.new(name);m.from_pydata(verts,[],faces);m.update();o=bpy.data.objects.new(name,m);bpy.context.collection.objects.link(o);m.materials.append(mat)
    if smooth:
        for f in m.polygons:f.use_smooth=True
    return o
def pipe(name,coords,r,mat):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3
    s=c.splines.new('POLY');s.points.add(len(coords)-1)
    for i,co in enumerate(coords):s.points[i].co=(*co,1)
    o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o);o.data.materials.append(mat);return o
# Wheel placeholders: black rubber with slightly crowned realistic outer shoulders.
for name,x,z,od,w,t in [('front',-75,10,20,12,68),('rear',75,15.125,30.25,16,84)]:
    for s in [-1,1]:
        yc=s*t/2
        prim_cyl(name+' tire',od/2,w,(x,yc,z),rubber,'Y',.65)
        y=s*(t+w)/2
        prim_cyl(name+' wheel dish',od*.32,.65,(x,y+s*.04,z),rim,'Y',.18)
        torus('wheel rim lip',(x,y+s*.35,z),od*.29,.35,rim,'Y')
        prim_cyl('hub',od*.115,.8,(x,y+s*.42,z),engine,'Y',.15)
        for i in range(5):
            a=i*2*math.pi/5
            prim_cyl('hub bolt',od*.027,.4,(x+od*.16*math.cos(a),y+s*.57,z+od*.16*math.sin(a)),metal,'Y',.08)
# Actual modeled jet intake and exhaust components. Front turbine is recessed at opening.
torus('inlet rim',(-129.2,0,18.3),8.25,.55,engine)
prim_cyl('inlet dark throat',7.8,.6,(-124,0,18.3),dark,'X')
for i in range(14):
    a=i*2*math.pi/14
    verts=[]
    for x in [-127.8,-126.65]:
        for r,ang in [(2.2,a),(7.4,a+.14),(7.4,a+.25),(2.2,a+.22)]:
            verts.append((x,r*math.cos(ang),18.3+r*math.sin(ang)))
    faces=[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
    mesh('inlet blade',verts,faces,engine)
cone('turbine spinner',.45,2.8,5.2,(-129.0,0,18.3),metal)
torus('afterburner outer rim',(129.5,0,18),9.5,1.0,metal)
torus('afterburner inner rim',(129.6,0,18),7.3,.55,engine)
prim_cyl('afterburner throat',8,.9,(124.8,0,18),dark,'X')
for i in range(12):
    a=i*2*math.pi/12
    verts=[]
    for x in [128.1,129.65]:
        for r,ang in [(7.8,a+.03),(10.0,a+.06),(10.0,a+.39),(7.8,a+.41)]:verts.append((x,r*math.cos(ang),18+r*math.sin(ang)))
    mesh('afterburner petal',verts,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],engine)
# Geometry projected onto CAD surface: lenses, canopy glazing, panel joins.
deps=bpy.context.evaluated_depsgraph_get()
def bvh(obj): return BVHTree.FromObject(obj,deps)
B=bvh(body);C=bvh(can)
def cast(tree,origin,direction,offset=.12):
    loc,n,_,dist=tree.ray_cast(Vector(origin),Vector(direction),200)
    if loc is None:return None
    # Offset towards ray source, robust even if normals are reversed.
    return tuple(loc-Vector(direction).normalized()*offset)
def patch(name,tree,origin_fn,direction,mat,offset=.1,nu=26,nv=14):
    verts=[];valid=[]
    for i in range(nu+1):
        for j in range(nv+1):
            pt=cast(tree,origin_fn(i/nu,j/nv),direction,offset)
            valid.append(pt is not None);verts.append(pt or (0,0,-100))
    faces=[]
    for i in range(nu):
        for j in range(nv):
            a=i*(nv+1)+j;q=(a,a+nv+1,a+nv+2,a+1)
            if all(valid[k] for k in q):faces.append(q)
    o=mesh(name,verts,faces,mat,True)
    # The glazing is actual thin surface geometry, not imagery.
    mod=o.modifiers.new('Panel thickness','SOLIDIFY');mod.thickness=.16
    return o
for s in [-1,1]:
    def wind(u,v):
        x=-15+27*u
        width=5.8+10.4*u
        return (x,s*(.65+(width-.65)*v),70)
    patch('Windshield '+str(s),C,wind,(0,0,-1),glass,.13)
    # Hood/canopy divider creates two low, rounded, framed windshields.
    def sidewin(u,v):
        x=12+30*u
        z0=35.0+1.4*math.sin(math.pi*u)
        z1=43.7-3.0*u+2*math.sin(math.pi*u)
        return (x,s*65,z0+(z1-z0)*v)
    patch('Side window '+str(s),C,sidewin,(0,-s,0),glass,.13)
    # Headlamps located low and outboard in the nose, rectangular with slight taper.
    def lamp(u,v):
        return (-170,s*(24.5+10.7*u),12.8+2.35*v+0.55*u)
    patch('Headlamp '+str(s),B,lamp,(1,0,0),amber,.2,24,8)
    # Low side engine piping and black inset trim, physically represented by tubular geometry.
    for k in range(3):
        pts=[]
        for i in range(32):
            u=i/31;x=-24+45*u;z=11.6+k*2.25+1.0*math.sin(u*math.pi)
            q=cast(B,(x,s*70,z),(0,-s,0),.85)
            if q:pts.append(q)
        if len(pts)>1:pipe('Exposed side manifold',pts,.68,metal if k==1 else engine)
    # Hood service-panel split, laid directly onto the smooth outer body surface.
    for start,end,yy in [(-102,-44,19.0),(-43,-27,17.0)]:
        pts=[]
        for i in range(45):
            u=i/44;x=start+(end-start)*u;y=s*(yy-.8*math.sin(math.pi*u))
            q=cast(B,(x,y,70),(0,0,-1),.035)
            if q:pts.append(q)
        if len(pts)>1:pipe('Recessed hood panel line (preview)',pts,.14,edge)
    # Vertical rear lamps on either side of the jet outlet.
    for dy in [17.2,23.0,28.4]:
        q=cast(B,(170,s*dy,15.6),(-1,0,0),.3)
        if q:
            prim_cyl('Rear light bezel',2.2,1.2,q,engine,'X',.15)
            prim_cyl('Rear light lens',1.7,.36,(q[0]+.73,q[1],q[2]),red,'X',.12)
# Reuse earlier undercarriage for visual context only; the new shell is not finalized.
try:
    bpy.ops.import_mesh.stl(filepath=str(p.parent/'output'/'_chassis.stl'))
    o=bpy.context.object;o.name='V1 reference chassis';o.data.materials.append(edge)
except:pass
# Studio ground and lighting
floor=material('Ground',(.22,.25,.30),0,.78)
bpy.ops.mesh.primitive_plane_add(size=1500,location=(0,0,-.13));ground=bpy.context.object;ground.data.materials.append(floor)
def aim(ob,at):ob.rotation_euler=(Vector(at)-ob.location).to_track_quat('-Z','Y').to_euler()
def area(pos,power,size,shape='DISK',size_y=None):
    bpy.ops.object.light_add(type='AREA',location=pos);o=bpy.context.object;o.data.energy=power;o.data.shape=shape;o.data.size=size
    if size_y and shape=='RECTANGLE':o.data.size_y=size_y
    aim(o,(0,0,25))
area((-155,-200,210),1650000,260,'RECTANGLE',145)
area((70,185,205),1950000,230,'RECTANGLE',145)
area((170,-60,140),1150000,140)
area((-200,60,65),550000,120)
bpy.ops.object.camera_add();cam=bpy.context.object;cam.data.type='ORTHO';cam.data.clip_end=2500;bpy.context.scene.camera=cam
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=48;sc.cycles.use_denoising=False
sc.world.color=(.35,.35,.35);sc.view_settings.view_transform='AgX'
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.render.resolution_percentage=100
for n,pos,target,scale,res in [
 ('three-quarter',(-340,-276,145),(0,0,23),310,(1400,825)),
 ('side',(0,-400,25),(0,0,25),292,(1400,600)),
 ('front',(-390,0,25),(-10,0,25),125,(1000,650)),
 ('rear',(390,0,25),(10,0,25),130,(1000,650)),
 ('rear-three-quarter',(330,-240,130),(5,0,24),310,(1400,825)),
 ('top',(0,0,400),(0,0,25),292,(1400,650))
]:
    ortho=n in ['side','front','rear','top'];ground.hide_render=ortho;sc.render.film_transparent=ortho
    cam.location=pos;aim(cam,target);cam.data.ortho_scale=scale
    sc.render.resolution_x,sc.render.resolution_y=res;sc.render.filepath=str(p/(n+'.png'));bpy.ops.render.render(write_still=True)
ground.hide_render=False;sc.render.film_transparent=False;cam.location=(-340,-276,145);aim(cam,(0,0,23));cam.data.ortho_scale=310;sc.render.resolution_x=1400;sc.render.resolution_y=825
bpy.ops.wm.save_as_mainfile(filepath=str(p/'batmobile-v2-design-review.blend'))
