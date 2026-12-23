import sys
sys.path.insert(0,"tools107")
from build import *
import cadquery as cq
a=cq.importers.importStep('release/CAD/rim-x4.step').val()
prof=(cq.Workplane('XZ').moveTo(2.80,9.35).lineTo(8.63,9.35).lineTo(8.63,15.92)
 .lineTo(8.44,15.92).lineTo(8.12,15.52).lineTo(7.93,15.52)
 .bezier([(6.78,13.42),(5.08,12.64),(3.82,12.64)],includeCurrent=True)
 .threePointArc((3.46645,12.78645),(3.32,13.14)).lineTo(3.32,15.74)
 .threePointArc((3.24385,15.92385),(3.06,16))
 .lineTo(2.8,16).close().revolve().val())
# Five rounded triangular recesses, centered channels on the broad spokes
slot=(cq.Workplane('XY',origin=(0,0,9.6)).moveTo(3.64,-.49).lineTo(6.93,-3.10).threePointArc((7.59,0),(6.93,3.10)).lineTo(3.64,.49).close().extrude(9).edges('|Z').fillet(.46).val())
channel=cq.Workplane('XY',origin=(5.58,0,10)).rect(4.02,.78).extrude(8).edges('|Z').fillet(.15).val()
window=slot.cut(prof.translate((0,0,-2.10)))
stripe=channel.cut(prof.translate((0,0,-.42)))
prof=prof.cut(*[tool.rotate((0,0,0),(0,0,1),angle+i*72) for tool,angle in [(window,54),(stripe,90)] for i in range(5)]).clean()
assert len(prof.Solids())==1 and prof.isValid()
cut=cq.Solid.makeCylinder(8.59,8,cq.Vector(0,0,9.4)).cut(cq.Solid.makeCylinder(2.89,9,cq.Vector(0,0,9.3)))
b=a.cut(cut).fuse(prof).clean()
print('STEP',b.isValid(),len(b.Solids()),b.Volume())
assert b.isValid() and len(b.Solids())==1
cq.exporters.export(b,'out/V119-rim-x4.step')
prof.exportStl('out/face-temp.stl',.004,.103,relative=False)
orig=M(t.load("release/STL/rim-x4.stl"))
face=M(t.load('out/face-temp.stl'))
r=((orig-(cyl(0,0,9.4,8,8.59)-cyl(0,0,9.3,9,2.89)))+face).simplify(.00001)
save(r,'V119-rim-x4')
for q in [orig-r,r-orig]:print('delta',q.bounding_box(),q.volume())
for dia,z in [(4,13.7),(2,7.7)]:
 assert abs((r^cyl(0,0,z,10,dia/2)).volume())<.0001
