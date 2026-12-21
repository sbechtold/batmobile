from pathlib import Path
import sys
import cadquery as cq
import numpy as np
import vtk
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent))
import build as b
sys.path.insert(0,str(P.parent))
from check import raster,overlap,meshcheck
d=b.d
# Flat 3mm plate, open on the motor-gear side. All layers identical.
# Four original V6 screw positions are retained exactly.
X0=-65.8;X1=-49.45;F_END=-60.75;R_START=-54.45
Y0=d.IY-9.25;Y1=d.IY+9.25;Y_NOTCH=d.IY-7.0
Z=b.KTOP;THICK=3.
def make():
 pts=[(X0,Y0),(X1,Y0),(X1,Y1),(R_START,Y1),(R_START,Y_NOTCH),(F_END,Y_NOTCH),(F_END,Y1),(X0,Y1)]
 p=cq.Workplane('XY').workplane(offset=Z).polyline(pts).close().extrude(THICK)
 for x in b.KX:
  for y in b.KY:p=p.cut(b.cyl(x,y,Z-.1,2.3,THICK+.2))
 return p.clean()
p=make()
assert p.val().isValid() and len(p.solids().vals())==1
name='front-drive-one-piece-cover-v7-flat'
assembly=P/(name+'-assembly.stl');printfile=P/(name+'.stl')
cq.exporters.export(p,str(assembly),tolerance=.01,angularTolerance=.06)
cq.exporters.export(p,str(P/(name+'.step')))
bb=p.val().BoundingBox()
q=p.translate((-(bb.xmin+bb.xmax)/2,-(bb.ymin+bb.ymax)/2,-bb.zmin))
cq.exporters.export(q,str(printfile),tolerance=.01,angularTolerance=.06)
meshcheck(printfile)
print('dimensions',bb.xlen,bb.ylen,bb.zlen,'volume',p.val().Volume())
# check real existing CAD parts. No intersection at nominal gear positions.
ch=cq.importers.importStep(str(b.F/'batmobile-front-drive-chassis-v6.step'))
g1=cq.importers.importStep(str(P.parent.parent/'rev5/out/front-drive-compound-gear-test.step'))
g2=cq.importers.importStep(str(b.F/'front-axle-bevel-gear-v6-tight.step'))
motor=d.cylx(-60.5,3,19,14.5,6)
for label,a in [('chassis',ch),('original compound gear',g1),('front axle gear',g2),('motor pinion',motor)]:
 vol=p.intersect(a).val().Volume()
 print(label,'overlap mm3',vol,flush=True)
 assert vol<1e-5
# worst-case rotating swept envelopes, not just nominal position
for label,a in [('spur sweep',d.cylx(-60.3,d.IY,10,13.48,5.6)),('bevel sweep',d.cylx(-68.55,d.IY,10,7.65,2.05)),('shaft sweep',d.cylx(-69,d.IY,10,3.8,21))]:
 vol=p.intersect(a).val().Volume()
 print(label,'overlap mm3',vol,flush=True)
 assert vol<1e-5
s=raster(b.F/'batmobile-drive-clearance-body-v6-assembly.stl')
c=raster(assembly);overlap('shell / cover',s,c);assert not (s&c).any()
# Confirm every horizontal cross-section has same footprint (constant z extrusion).
for z in [Z+.1,Z+1.5,Z+2.9]:
 a=p.intersect(b.box(-57.5,d.IY,z-.025,30,30,.05))
 print('section',z,'area mm2',a.val().Volume()/.05)
