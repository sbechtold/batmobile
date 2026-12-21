import build_drive as d
import cadquery as cq
# Cheap functional test block: actual front 79mm of revised chassis, including motor saddle pair; use same 60mm axle.
p=d.chassis().intersect(d.box(-49,0,2.5,84,80,25)).clean()
d.save(p,'front-drive-test-chassis')
# Orient axle gear flat on large end (axis vertical), and compound gear with spur gear down.
# Assembly STL and STEP retain world pose; printing copies use build-plate origin.
g1,g2=d.gears()
for g,n,axis,angle in [(g1,'front-drive-compound-gear-test',(0,1,0),-90),(g2,'front-axle-bevel-gear-test',(1,0,0),90)]:
 g=g.rotate((0,0,0),axis,angle);bb=g.val().BoundingBox();g=g.translate((-(bb.xmin+bb.xmax)/2,-(bb.ymin+bb.ymax)/2,-bb.zmin))
 cq.exporters.export(g,str(d.F/(n+'.stl')),tolerance=.025,angularTolerance=.08)
