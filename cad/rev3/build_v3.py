"""Reference-traced subdivision surface model. All dimensions mm; nose = negative X.
Build with: blender -b -t 8 --python rev3/build_v3.py
The exterior is a review model, not a hollowed printable assembly.
"""
import bpy, math
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
from pathlib import Path
P=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
# Reference dimension normalization: 236.25 inch original side blueprint scaled to 235 mm.
L=235.;XF=-72.12;XR=66.88;ODF=20.;ODR=30.25;ZF=ODF/2;ZR=ODR/2
TF=64.;TR=78.;WF=12.;WR=16.;GROUND=3.;SEAM=6.5
AXLE_BORE=5.2;BASE_T=3.5;SHELL_T=2.;SCREW_HEAD_D=4.3;SCREW_HEAD_H=2.1;SCREW=6.;SCREW_CLEAR=2.3
def mat(name,col,metal=0,rough=.4):
 m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);m.use_nodes=True
 bs=m.node_tree.nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*col,1);bs.inputs['Metallic'].default_value=metal;bs.inputs['Roughness'].default_value=rough
 return m
body=mat('Satin black body',(.027,.029,.034),.45,.36)
rim=mat('Black metallic trim',(.035,.038,.044),.70,.30)
rubber=mat('Rubber',(.017,.019,.020),0,.71)
dark=mat('Deep cavity',(.004,.004,.005),.1,.69)
glass=mat('Smoked windshield',(.023,.047,.047),.38,.19)
metal=mat('Dark turbine machinery',(.13,.15,.16),.75,.39)
chrome=mat('Brushed hardware',(.26,.27,.29),.77,.31)
yellow=mat('Yellow headlight lens',(.62,.42,.065),.22,.25)
red=mat('Ruby red lamp',(.40,.017,.013),.22,.3)
white=mat('Reverse lamp',(.50,.52,.48),.15,.26)
def mesh(name,verts,faces,ma,sub=0):
 me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update()
 ob=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(ob);me.materials.append(ma)
 for f in me.polygons:f.use_smooth=True
 if sub:
  md=ob.modifiers.new('Editable Catmull-Clark surface','SUBSURF');md.subdivision_type='CATMULL_CLARK';md.levels=sub;md.render_levels=sub
 return ob
def rings(name,rs,ma=body,sub=2,cap=True):
 N=len(rs[0]);v=[p for r in rs for p in r];f=[]
 for i in range(len(rs)-1):
  for j in range(N):a=i*N+j;b=i*N+(j+1)%N;f.append((a,b,b+N,a+N))
 if cap:f.extend([tuple(reversed(range(N))),tuple((len(rs)-1)*N+j for j in range(N))])
 return mesh(name,v,f,ma,sub)
def apply(ob,mod):
 bpy.context.view_layer.objects.active=ob;ob.select_set(True);bpy.ops.object.modifier_apply(modifier=mod.name);ob.select_set(False)
def cube(name,loc,sc,ma=None,bevel=0):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=sc
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if ma:o.data.materials.append(ma)
 if bevel:
  mod=o.modifiers.new('Rounded edges','BEVEL');mod.width=bevel;mod.segments=4;apply(o,mod)
 return o
def cutter(ob,tool,name):
 md=ob.modifiers.new(name,'BOOLEAN');md.operation='DIFFERENCE';md.solver='EXACT';md.object=tool
 tool.hide_render=True;tool.display_type='WIRE';tool.hide_set(True)
 return md
def cyl(name,r,d,loc,ma,axis=(1,0,0),bevel=.12):
 bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=r,depth=d,location=loc)
 o=bpy.context.object;o.name=name;o.rotation_euler=Vector(axis).to_track_quat('Z','Y').to_euler();o.data.materials.append(ma)
 if bevel:
  md=o.modifiers.new('Edge radius','BEVEL');md.width=bevel;md.segments=3
  o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
 return o
def torus(name,loc,R,r,ma,axis=(1,0,0)):
 bpy.ops.mesh.primitive_torus_add(major_segments=96,minor_segments=16,location=loc,major_radius=R,minor_radius=r)
 o=bpy.context.object;o.name=name;o.rotation_euler=Vector(axis).to_track_quat('Z','Y').to_euler();o.data.materials.append(ma)
 for f in o.data.polygons:f.use_smooth=True
 return o
def pipe(name,coords,r,ma):
 c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3
 s=c.splines.new('POLY');s.points.add(len(coords)-1)
 for i,co in enumerate(coords):s.points[i].co=(*co,1)
 o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o);c.materials.append(ma);return o
# Coordinate traces from Robert Lattin's top and side drawings; width at stations,
# with front fender ramps and hood plateau matched to the museum photograph.
# x, inner y, outer y, top Z, bottom Z; front tips are separate from turbine.
F=[
(-117.5,14.8,23,10.2,6.6),(-116.7,14.5,25.2,12.3,6.5),(-113.5,14.6,30.0,16.7,6.5),
(-109,15.2,34.6,21.7,6.5),(-102,15.7,37.6,27.6,6.5),(-94,16.0,39.0,32.1,6.5),
(-85,16.2,39.55,35.6,6.5),(-75,16.5,39.7,36.0,6.5),(-62,17.0,39.65,35.7,6.5),
(-49,17.2,39.5,35.1,6.5),(-45,17.5,39.3,34.8,6.5),(-42,17.7,35.2,34.6,6.5),
(-35,18.0,34.5,34.3,6.5),(-24,18.3,33.2,34.0,6.5),(-11,18.5,31.3,33.6,6.5),
(0,19.5,31.0,33.7,6.5),(11,20.5,32.5,34.7,6.5),(20,22.0,35.0,36.7,6.5),
(28,23.5,40.0,38.8,6.5),(38,24.4,45.5,41.6,6.5),(48,25.0,46.6,43.2,6.5),
(61,25.0,46.8,43.8,6.5),(74,25.0,46.6,42.7,6.5),(84,25.0,46.3,39.5,6.5),
(94,25.0,45.6,32.9,6.5),(101,25.0,44.0,26.6,6.5),(104,25.0,41.8,23.4,6.5),
(105.2,25.5,39.0,22.0,6.5)]
def fend(side):
 rs=[]
 for x,inn,out,t,b in F:
  w=out-inn;d=t-b
  # Broad, almost planar crown, crisp upright outside and gently scooped inner face.
  yz=[(inn+.07*w,b),(inn,b+.12*d),(inn,b+.65*d),(inn+.02*w,t-.16*d),
      (inn+.12*w,t-.026*d),(inn+.36*w,t),(inn+.64*w,t+.08),(inn+.82*w,t-.02*d),
      (out-.04*w,t-.11*d),(out,t-.22*d),(out,b+.38*d),(out-.01*w,b+.12*d),
      (out-.08*w,b),(inn+.55*w,b)]
  pts=[(x,side*y,z) for y,z in yz];rs.append(pts if side==1 else list(reversed(pts)))
 ob=rings(('Right' if side>0 else 'Left')+' traced fender + rear haunch',rs,body,2)
 return ob
fenders=[fend(-1),fend(1)]
# Main central hood. At the nose, the open spaces between nacelle and fender are deliberate.
# Hood width slopes very little until the canopy, top slopes only gently as in side drawing.
H=[(-97.0,13.2,34.3),(-94.5,14.8,36.0),(-91.7,16.0,36.3),(-86,17.6,35.8),(-72,18,35.5),(-57,18.4,35.1),
(-42,19.6,34.6),(-28,23.2,34.0),(-15,28.5,33.8),(-5,30.0,33.9),(12,32.0,34.6),
(29,35.5,35.8),(45,35.8,36.5),(65,34.5,35.6),(80,33.5,33.0),(94,32.0,30.0),(102,31,26),(105,29.5,23.0)]
def central():
 rs=[]
 for x,w,t in H:
  d=t-SEAM
  yz=[(-w*.85,SEAM),(-w,SEAM+.13*d),(-w,SEAM+.55*d),(-w*.93,t-.12*d),(-w*.80,t-.035*d),
     (-w*.50,t-.01*d),(-w*.15,t),(0,t+.18),(w*.15,t),(w*.50,t-.01*d),(w*.80,t-.035*d),
     (w*.93,t-.12*d),(w,SEAM+.55*d),(w,SEAM+.13*d),(w*.85,SEAM),(0,SEAM)]
  rs.append([(x,y,z) for y,z in yz])
 return rings('Low central hood and rear deck',rs,body,2)
hood=central()
# Turbine: sloped open bellmouth, compound rim and inset rotor. Outer lip is not a separate tube on hood.
def ellipse_loop(x,ry,rz,cz,tilt=0,N=64):
 return [(x+tilt*math.sin(a),ry*math.cos(a),cz+rz*math.sin(a)) for a in [i*2*math.pi/N for i in range(N)]]
nacelle=rings('Recessed turbine bellmouth / body shroud',[
 ellipse_loop(-77,17.5,14.5,21.8,0),ellipse_loop(-85,17.0,15.0,21.8,.8),
 ellipse_loop(-94.5,16.1,15.9,22.4,3.2),ellipse_loop(-100.1,15.6,15.3,22.0,5.1),
 ellipse_loop(-100.9,14.5,14.0,22.0,4.9),ellipse_loop(-99.5,13.2,12.8,22.1,4.0),
 ellipse_loop(-94.0,12.5,12.0,22.1,1.0),ellipse_loop(-87,12.25,11.85,22.1,0)],body,2,False)
# Cut matching turbine clearance through central body, preserving ring mouth.
ct=cyl('Intake cavity cutting volume',12.3,30,(-100,0,22.1),dark,(1,0,0),0);cutter(hood,ct,'Open recessed turbine throat')
# Tire clearance is a real Boolean on fender control-cage objects after subdivision.
for ob,s in zip(fenders,[-1,1]):
 for x,z,od,track,w in [(XF,ZF,ODF,TF,WF),(XR,ZR,ODR,TR,WR)]:
  r=od/2+1.2;edge=track/2-w/2-1.3
  tool=cyl('Wheel arch envelope cutter',r,33,(x,s*(edge+16.5),z),dark,(0,1,0),0)
  cutter(ob,tool,'LEGO wheel clearance')
  # Diameter + clearance is sufficient to open the arch through the 6.5 mm mating plane.
 # Recessed headlamp pocket: the rectangular lens sits in the fender tip, not on the surface.
 tool=cube('Headlamp recessed pocket',(-116.4,s*24.1,11.5),(14.0,13.0,4.6),None,.65);cutter(ob,tool,'Headlamp recess')
 # Rounded lens inserted into the pocket at x=-110.0.
 lamp=cube('Inset headlamp bezel',(-110.15,s*24.1,11.5),(1.3,12.5,3.9),rim,.5)
 lens=cube('Inset warm-yellow headlamp',(-110.93,s*24.1,11.5),(.55,10.9,2.6),yellow,.4)
 # Low projecting bumper lip follows the reference front tip.
 rs=[]
 for x,inn,out in [(-118.1,14.5,21.0),(-117.5,14.1,25.4),(-115.3,14.7,30.4),(-111,15.0,34.8),(-102,16.0,37.1),(-96,16.5,37.4)]:
  zz=6.4;pts=[(x,s*y,z) for y,z in [(inn,zz),(inn,zz+1.3),(out-.6,zz+1.3),(out,zz+.65),(out-.6,zz),(inn+.2,zz)]];rs.append(pts if s>0 else pts[::-1])
 rings('Projecting split front bumper lip',rs,body,2)
# Recessed rotor dark backing, radial vanes, elongated central blunt spinner (real geometry).
cyl('Turbine deep backing',11.7,.9,(-88.8,0,22.1),dark,(1,0,0),0)
torus('Recessed rotor circular rim',(-90.0,0,22.1),10.6,.45,rim)
for i in range(16):
 a=i*math.tau/16
 vs=[]
 for x in [-91.9,-89.0]:
  for r,b in [(3.8,a),(10.4,a+.10),(10.5,a+.19),(3.8,a+.16)]:
   vs.append((x,r*math.cos(b),22.1+r*math.sin(b)))
 mesh('Turbine vane',vs,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],rim)
rings('Turbine axial bullet spinner',[ellipse_loop(x,r,r,22.1,0,48) for x,r in [(-112.7,.65),(-112.2,1.9),(-110,3.35),(-106,3.7),(-94,3.6),(-89,3.3)]],rim,2)
# Canopy directly traced from side (sloped shallow windshield, low roof, raised roof scoop behind).
# x, half width lower lip, bottom, crown height, half-width of roof.
C=[(-22.5,2.6,33.0,34.2,1.3),(-21,8.8,33,35.3,5.0),(-18,16.5,33.0,37.8,10.0),
(-13,20.5,33.0,42.5,12.7),(-7,23.0,33.6,44.6,14.0),(3,24.7,34.0,45.8,15.0),
(16,25.4,34.4,47.2,16.0),(27,25.4,34.8,47.7,16.4),(33,23.5,35.1,47.5,15.8),
(43,20.0,35.4,43.0,13.5),(54,15,36.0,39.0,10.0),(60,7.5,36.0,37.1,4.0)]
def canopy():
 rs=[]
 for x,w,b,t,rt in C:
  d=t-b
  yz=[(-w*.91,b),(-w,b+.12*d),(-w*.96,b+.37*d),(-w*.83,b+.72*d),(-rt,t-.09*d),(-rt*.62,t-.01*d),
      (0,t),(rt*.62,t-.01*d),(rt,t-.09*d),(w*.83,b+.72*d),(w*.96,b+.37*d),(w,b+.12*d),(w*.91,b),(0,b)]
  rs.append([(x,y,z) for y,z in yz])
 return rings('Low wraparound sliding canopy',rs,body,2)
can=canopy()
# Raised rear roof intake, distinctive forward-facing horizontal scoop, taper down rearwards.
def scoop_section(x,w,b,t):
 d=t-b
 yz=[(-w*.84,b),(-w,b+.15*d),(-w*.96,b+.62*d),(-w*.76,t-.06*d),(-w*.48,t),(0,t),(w*.48,t),(w*.76,t-.06*d),(w*.96,b+.62*d),(w,b+.15*d),(w*.84,b),(0,b)]
 return [(x,y,z) for y,z in yz]
roof=rings('Raised rear cockpit air scoop',[scoop_section(*q) for q in [(25.7,12.8,45.4,49.0),(26.5,15.0,45.3,52.0),(29.0,15.8,45,54.0),(35,15.7,43.0,54.2),(44,14.6,41.0,50.2),(54,12.0,38.3,45.4),(64,8,36.0,39.6),(68,4,35.8,37)]],body,2)
tool=cube('Roof intake aperture cutter',(26.4,0,49.9),(8.4,24.0,5.1),None,2.0);cutter(roof,tool,'Open roof intake')
cube('Dark recessed roof scoop face',(30.25,0,49.9),(.7,22.0,4.0),dark,1.6)
# Swept scalloped fins: each trailing edge is hand traced from Fig. 5 + museum profile.
# Build thin 3-D sculptural surface with variable thickness; bevel edges, corrugated trailing ridges.
def fin(s):
 # contour counter-clockwise in side plane, three scallops and rearward point.
 contour=[(20,33.9),(30,38),(43,42.8),(59,46.9),(78,50.4),(94,52.2),(108,52.7),(115,52.0),(117.5,50.9),
 (114,49.2),(111.5,47.8),(111.9,46.6),(115.0,45.4),(112.1,44.0),(108.6,42.8),(108.5,41.7),(111.5,40.2),
 (108.2,38.9),(104.7,37.3),(104.8,36.2),(108.2,34.7),(103.8,33.1),(100.8,31.6),(101.4,30.0),(104.6,28.5),
 (99,27.5),(92,28.5),(82,31.8),(70,33.1),(54,33.1),(39,32.4)]
 v=[]
 for side in [-1,1]:
  for x,z in contour:
   y=31.8+5.1*(x-20)/97.5+1.3*math.sin((x-20)/97.5*math.pi)
   width=1.0+3.1*max(0,1-(z-33)/18)*max(0,1-((x-75)/55)**2)
   v.append((x,s*(y+side*width/2),z))
 n=len(contour);f=[tuple(reversed(range(n))),tuple(range(n,2*n))]
 for i in range(n):j=(i+1)%n;f.append((i,j,j+n,i+n))
 o=mesh('Scalloped batwing fin',v,f,body)
 md=o.modifiers.new('Smooth rounded batwing edges','BEVEL');md.width=.6;md.segments=4
 o.modifiers.new('Weighted surface normals','WEIGHTED_NORMAL')
 # Sweeping crease ribs lie on the outside of the wing, just enough to show reference scallops.
 for zoff,xe in [(0,113.5),(-5.4,110.0),(-10.7,106.7)]:
  coords=[]
  for i in range(28):
   u=i/27;x=55+(xe-55)*u;z=36.3+(.9+zoff*.039)*14*math.sin(u*math.pi/2)+zoff*(u**.4)
   if z<34:continue
   y=31.8+5.1*(x-20)/97.5+1.3*math.sin((x-20)/97.5*math.pi)+1.05
   coords.append((x,s*y,z))
  if len(coords)>2:pipe('Batwing sculptural rib',coords,.45,body)
 return o
fins=[fin(-1),fin(1)]
# Side intake forms: short canted elliptical bellmouth just ahead of the rear wheel.
def orient_ring(name,center,axis,ro,ri,depth,ma):
 a=Vector(axis).normalized();u=a.cross(Vector((0,0,1))).normalized();v=u.cross(a).normalized();c=Vector(center);rs=[]
 for d,r in [(0,ro*.96),(.5,ro),(1.8,ro),(depth,ro*.91),(depth,ri),(1.2,ri),(0,ri*.98)]:
  rs.append([tuple(c+a*d+u*(r*math.cos(t))*0.80+v*r*math.sin(t)) for t in [i*math.tau/64 for i in range(64)]])
 return rings(name,rs,ma,2,False)
for s in [-1,1]:
 # inlet faces forward and outwards, lies low in rocker side.
 axis=Vector((.8,-s*.60,0))
 center=(10.8,s*33.0,16.7)
 orient_ring('Side turbine inlet bellmouth',center,axis,10.0,8.2,10.5,body)
 cyl('Deep side inlet',7.5,1,tuple(Vector(center)+axis*8.2),dark,axis,0)
 # Stacked sculpted air gills above/before rear wheel, initially solid preview trim.
 for j in range(6):
  z=8.8+j*3.15;x=31.2+j*.45
  pts=[(x-5.1,s*(43.0-j*.42),z),(x-3.0,s*(44.0-j*.42),z+.25),(x+1.2,s*(44.5-j*.42),z+.20),(x+4.8,s*(43.0-j*.42),z)]
  pipe('Stacked side gill lips',pts,.75,rim)
 # Mechanical pipes located between axles along bottom of waist.
 for k in range(3):
  coords=[(-37,s*(33.6-k*.35),9.2+k*1.5),(-30,s*(32.5-k*.35),9.2+k*1.5),(-18,s*32,10.8+k*1.55),(-5,s*32.8,11.6+k*1.5),(6,s*33.0,12.7+k*1.4)]
  pipe('Exposed lower side pipe',coords,.68,metal if k!=1 else chrome)
# Actual jet exhaust centered in tail, and period-accurate vertical rear lights.
orient_ring('Rear jet nozzle fairing',(105,0,16.5),(-1,0,0),11.2,8.4,12,body)
torus('Rear jet metallic lip',(105.6,0,16.5),9.6,.75,metal)
cyl('Rear exhaust throat',8.9,1,(101.8,0,16.5),dark,(1,0,0),0)
for s in [-1,1]:
 for n,z,r,ma in [('stop',17.8,2.7,red),('reverse',10.9,1.65,white)]:
  cyl('Rear lamp bezel',(r+.35),1.2,(104.8,s*36.3,z),rim,(1,0,0),.2)
  cyl('Rear '+n+' lamp',r,.6,(105.4,s*36.3,z),ma,(1,0,0),.17)
 for y in [14,20]:
  torus('Rear small exhaust outlet',(105.2,s*y,8.5),1.7,.38,metal)
  cyl('Small exhaust deep face',1.5,.5,(104.5,s*y,8.5),dark,(1,0,0),0)
# Real wheel placeholders represented to actual selected diameter. Widths are provisional.
for x,z,od,w,t in [(XF,ZF,ODF,WF,TF),(XR,ZR,ODR,WR,TR)]:
 for s in [-1,1]:
  yc=s*t/2
  cyl('LEGO tire envelope',od/2,w,(x,yc,z),rubber,(0,1,0),.5)
  y=s*(t+w)/2
  cyl('Black wheel steel dish',od*.32,.75,(x,y+s*.05,z),rim,(0,1,0),.15)
  torus('Wheel rim raised lip',(x,y+s*.42,z),od*.29,.3,rim,(0,1,0))
  cyl('Wheel center cap',od*.12,1.0,(x,y+s*.48,z),rim,(0,1,0),.18)
# Project glazing onto evaluated subdivided canopy. Facing-front ray creates correctly horizontal wraparound panes.
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
def bvh(o):return BVHTree.FromObject(o,dg)
cb=bvh(can)
def cast(tree,o,d,off=.12):
 q,n,i,dist=tree.ray_cast(Vector(o),Vector(d),300)
 return tuple(q-Vector(d).normalized()*off) if q is not None else None
def patch(name,tree,fn,d,ma,nu=25,nv=12,off=.11):
 v=[];ok=[]
 for i in range(nu+1):
  for j in range(nv+1):
   q=cast(tree,fn(i/nu,j/nv),d,off);ok.append(q is not None);v.append(q or (0,0,-30))
 faces=[]
 for i in range(nu):
  for j in range(nv):
   a=i*(nv+1)+j;q=(a,a+nv+1,a+nv+2,a+1)
   if all(ok[k] for k in q):faces.append(q)
 ob=mesh(name,v,faces,ma)
 md=ob.modifiers.new('Thin modeled glazing','SOLIDIFY');md.thickness=.12
 return ob
for s in [-1,1]:
 def windshield(u,v):
  y=s*(1.1+17.0*u)
  zlo=35.2+1.15*u*u;zhi=43.0+1.0*u-.5*u*u
  return (-140,y,zlo+(zhi-zlo)*v)
 patch('Left/right divided front windshield',cb,windshield,(1,0,0),glass,35,16)
 def sw(u,v):
  x=-5.5+34*u;lo=36.0+.65*u;hi=43.9+1.55*u-2.5*u**5
  return (x,s*70,lo+(hi-lo)*v)
 patch('Wraparound side window',cb,sw,(0,-s,0),glass,36,14)
 # Side front brake louvers: three slanted inset-looking strips projected to front fender.
 tree=bvh(fenders[0 if s<0 else 1])
 for j in range(3):
  pts=[]
  for i in range(21):
   u=i/20;x=-110.5+j*4.4+u*5;z=8.5+u*9.5+j*.9
   q=cast(tree,(x,s*70,z),(0,-s,0),.16)
   if q:pts.append(q)
  if len(pts)>2:pipe('Front brake louver',pts,.55,dark)
 # Hood service access panel lines with vent bars on the shoulder inboard of fender.
 for j in range(5):
  pts=[]
  for i in range(12):
   y=s*(23.5+7.5*i/11);x=-40+j*1.45
   q=cast(tree,(x,y,70),(0,0,-1),.13)
   if q:pts.append(q)
  if len(pts)>2:pipe('Hood vent bar',pts,.29,dark)
 # two rear deck vent banks
 htree=bvh(hood)
 for j in range(6):
  pts=[]
  for i in range(15):
   y=s*(3.3+10*i/14);x=76+j*1.6
   q=cast(htree,(x,y,70),(0,0,-1),.17)
   if q:pts.append(q)
  if len(pts)>2:pipe('Rear deck cooling vent',pts,.4,dark)
# Reference planes aligned to shared mm scale (original patent outline crop).
refs=bpy.data.collections.new('ORTHOGRAPHIC REFERENCES — original design patent');bpy.context.scene.collection.children.link(refs)
for name,fn,loc,rot,size in [
 ('SIDE','orthographic-side.png',(0,60,26),(math.pi/2,0,0),L*861/838),
 ('TOP','orthographic-top.png',(0,0,-12),(0,0,0),L*860/843),
 ('FRONT','orthographic-front.png',(125,0,26),(math.pi/2,0,math.pi/2),94*312/293)]:
 image=bpy.data.images.load(str(P/fn));image.pack()
 o=bpy.data.objects.new(name+' original reference (aligned)',None);o.empty_display_type='IMAGE';o.data=image;o.empty_display_size=size;o.location=loc;o.rotation_euler=rot;o.color[3]=.43;o.hide_render=True;o.show_empty_image_perspective=False;refs.objects.link(o);o.hide_set(True)
# Metadata explicitly records mechanical constraints for post-approval integration.
scene=bpy.context.scene
for k,v in dict(model_length=L,wheelbase=XR-XF,front_wheel_od=ODF,rear_wheel_od=ODR,axle_bore=AXLE_BORE,ground_clearance=GROUND,chassis_thickness=BASE_T,shell_thickness=SHELL_T,M2_screw_length=SCREW,head_diameter=4.,head_height=2.,counterbore_diameter=SCREW_HEAD_D,counterbore_depth=SCREW_HEAD_H,clearance_bore=SCREW_CLEAR).items():scene[k]=v
# Studio lighting
floor=mat('Studio floor',(.25,.27,.30),0,.78)
bpy.ops.mesh.primitive_plane_add(size=1000,location=(0,0,-.1));ground=bpy.context.object;ground.data.materials.append(floor)
def aim(o,target):o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
def area(pos,power,size,sy=None):
 bpy.ops.object.light_add(type='AREA',location=pos);o=bpy.context.object;o.data.energy=power;o.data.shape='RECTANGLE' if sy else 'DISK';o.data.size=size
 if sy:o.data.size_y=sy
 aim(o,(0,0,22))
area((-140,-180,205),1000000,220,135);area((60,160,180),1350000,210,125);area((150,-75,140),900000,145);area((-175,50,80),600000,130)
bpy.ops.object.camera_add();cam=bpy.context.object;scene.camera=cam;cam.data.type='ORTHO';cam.data.clip_end=2000
scene.render.engine='CYCLES';scene.cycles.samples=32;scene.cycles.use_denoising=False;scene.world.color=(.35,.35,.35);scene.view_settings.view_transform='AgX';scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGBA'
views=[('three-quarter',(-300,-248,135),(0,0,23),275,(1300,780)),('side',(0,-350,26),(0,0,26),260,(1400,520)),('front',(-360,0,26),(0,0,26),107,(980,600)),('rear',(360,0,26),(0,0,26),107,(980,600)),('top',(0,0,360),(0,0,25),260,(1400,620)),('rear-three-quarter',(285,-220,135),(0,0,23),275,(1300,780))]
# Save editable control cages and packed reference images before rendering.
def set_view(n,pos,target,scale,res):
 ortho=n in ['side','front','rear','top'];ground.hide_render=ortho;scene.render.film_transparent=ortho
 cam.location=pos;aim(cam,target);cam.data.ortho_scale=scale;scene.render.resolution_x,scene.render.resolution_y=res;scene.render.resolution_percentage=100
set_view(*views[0])
bpy.ops.wm.save_as_mainfile(filepath=str(P/'batmobile-v3-exterior.blend'))
for view in views:
 set_view(*view);scene.render.filepath=str(P/(view[0]+'.png'));bpy.ops.render.render(write_still=True)
