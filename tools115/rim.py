from shell import *
import cadquery as cq
a=cq.importers.importStep('release/CAD/rim-x4.step').val()
# A deep dish, convex central web, flat M2 land and continuous perimeter bead.
prof=(cq.Workplane('XZ').moveTo(2.80,9.35).lineTo(8.63,9.35).lineTo(8.63,15.92)
 .lineTo(8.44,15.92).lineTo(8.14,15.52).lineTo(7.84,15.50).lineTo(7.72,14.99)
 .lineTo(7.65,11.83).threePointArc((7.51,11.48),(7.15,11.38))
 .lineTo(6.91,11.38).lineTo(5.34,12.52)
 .threePointArc((4.06,13.66),(3.58,14.94)).lineTo(3.58,15.69)
 .threePointArc((3.489,15.909),(3.27,16)).lineTo(2.80,16).close().revolve().val())
slots=[]
for f in a.Faces():
 if abs(f.Center().z-13.85)<.001:
  v=f.Center();wire=f.outerWire().scale(.70).translate((v.x*.224,v.y*.224,.25))
  slots.append(cq.Solid.extrudeLinear(wire,[],cq.Vector(0,0,7)))
assert len(slots)==7
floor=prof.translate((0,0,-.64))
prof=prof.cut(*[p.cut(floor) for p in slots]).clean()
dots=[cq.Solid.makeCone(.345,.255,.32,cq.Vector(7.13*np.cos(q),7.13*np.sin(q),11.32)) for q in np.arange(14)*np.pi/7]
prof=prof.fuse(*dots).clean()
assert len(prof.Solids())==1 and prof.isValid()
cut=cq.Solid.makeCylinder(8.59,8,cq.Vector(0,0,9.4)).cut(cq.Solid.makeCylinder(2.89,9,cq.Vector(0,0,9.3)))
b=a.cut(cut).fuse(prof).clean()
print('STEP',b.isValid(),len(b.Solids()),b.Volume())
assert b.isValid() and len(b.Solids())==1
cq.exporters.export(b,'out/V115-rim-x4.step')
prof.exportStl('out/face-temp.stl',.004,.103,relative=False)
orig=M(t.load("release/STL/rim-x4.stl"))
face=M(t.load('out/face-temp.stl'))
r=((orig-(cyl(0,0,9.4,8,8.59)-cyl(0,0,9.3,9,2.89)))+face).simplify(.00001)
save(r,'V115-rim-x4')
for q in [orig-r,r-orig]:print('delta',q.bounding_box(),q.volume())
for dia,z in [(4,13.7),(2,7.7)]:
 assert abs((r^cyl(0,0,z,10,dia/2)).volume())<.0001
save(cyl(0,0,7.7,6.01,1)+cyl(0,0,13.7,2,2)-md.Manifold.cylinder(2,.9,quality=6).translate((0,0,14.6)),'demo-screw')
