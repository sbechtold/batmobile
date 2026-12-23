import sys
sys.path.insert(0,"tools107")
from build import *
import cadquery as cq
a=cq.importers.importStep('release/CAD/rim-x4.step').val()
prof=(cq.Workplane('XZ').moveTo(2.80,9.35).lineTo(8.63,9.35).lineTo(8.63,15.92)
 .lineTo(8.44,15.92).lineTo(8.12,15.52).lineTo(7.93,15.52).lineTo(7.88,12.68)
 .threePointArc((7.70,12.50),(7.54,12.59))
 .bezier([(6.46,14.54),(4.67,16),(3.02,16)],includeCurrent=True)
 .lineTo(2.8,16).close().revolve().val())
# Leave ten radial ribs over an unbroken dished web
slot=(cq.Workplane('XY',origin=(0,0,10)).moveTo(3.35,-.63).lineTo(7.31,-1.82).threePointArc((7.48,0),(7.31,1.82)).lineTo(3.35,.63).close().extrude(8).edges('|Z').fillet(.47).val())
floor=prof.translate((0,0,-1.45))
cutout=slot.cut(floor)
prof=prof.cut(*[cutout.rotate((0,0,0),(0,0,1),18+i*36) for i in range(10)]).clean()
assert len(prof.Solids())==1 and prof.isValid()
cut=cq.Solid.makeCylinder(8.59,8,cq.Vector(0,0,9.4)).cut(cq.Solid.makeCylinder(2.89,9,cq.Vector(0,0,9.3)))
b=a.cut(cut).fuse(prof).clean()
print('STEP',b.isValid(),len(b.Solids()),b.Volume())
assert b.isValid() and len(b.Solids())==1
cq.exporters.export(b,'out/V117-rim-x4.step')
prof.exportStl('out/face-temp.stl',.004,.103,relative=False)
orig=M(t.load("release/STL/rim-x4.stl"))
face=M(t.load('out/face-temp.stl'))
r=((orig-(cyl(0,0,9.4,8,8.59)-cyl(0,0,9.3,9,2.89)))+face).simplify(.00001)
save(r,'V117-rim-x4')
for q in [orig-r,r-orig]:print('delta',q.bounding_box(),q.volume())
for dia,z in [(4,13.7),(2,7.7)]:
 assert abs((r^cyl(0,0,z,10,dia/2)).volume())<.0001
