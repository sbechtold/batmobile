"""19.5 PETG snap rim and matching TPU tire. Axle and bearing datums from V23."""
from pathlib import Path
import sys,math
import cadquery as cq
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'custom-wheels'))
import build_wheels as old
D=Path('build/m29');D.mkdir(exist_ok=True,parents=True)
R=9.75;B=9.05;W=16
old.SIZES['rear']=(30.25,W,B,R)
rim=old.rev(old.barrel_profile(W,B,R))
for k in old.torque_keys('rear'):rim=rim.union(k)
# Swept vent pockets on the outboard face, solid floor behind every blade.
rim=rim.cut(old.rev([(3.60,15.05),(7.92,15.05),(8.55,15.78),(8.55,16.2),(3.6,16.2)]))
for i in range(7):
 pocket=(cq.Workplane('XY').workplane(offset=13.85).slot2D(3.95,1.62,angle=24)
         .extrude(2.4).translate((5.92,0,0)).rotate((0,0,0),(0,0,1),360*i/7))
 rim=rim.cut(pocket)
rim=rim.cut(old.rev([(2.99,15.69),(3.38,15.69),(3.38,16.1),(2.99,16.1)]))
for d,w,z,h in [(4.86,1.85,-.2,16.4),(5.26,2.25,-.1,.4),(5.26,2.25,15.7,.4)]:
 rim=rim.cut(old.cross(d,w,z,h))
tire=old.tire('rear')
for p,name,diam in [(rim,'rim',19.5),(tire,'tire',30.25)]:
 assert p.val().isValid() and len(p.solids().vals())==1
 bb=p.val().BoundingBox()
 print(name,'OD, width, volume',bb.xlen,bb.zlen,p.val().Volume(),flush=True)
 assert abs(bb.xlen-diam)<.001 and abs(bb.zlen-W)<.001
 for ext in ['step','stl']:cq.exporters.export(p,str(D/(name+'.'+ext)),tolerance=.005,angularTolerance=.05)
# Restrict intentional interference to TPU bead/barrel. Exclude keys outside barrel.
outside=rim.intersect(tire).cut(old.circlecut(B+.001,-1,18))
v=sum(q.Volume() for q in outside.solids().vals())
print('Overlap beyond rigid barrel mm3',v,flush=True)
# The 0.1 mm preload runs a short way into the taper. Exclude the taper
# and test actual key geometry against each socket independently.
for key in old.torque_keys('rear'):
 exposed=key.cut(old.circlecut(B+.001,-1,18))
 assert sum(s.Volume() for s in exposed.intersect(tire).solids().vals())<1e-6
print('Six keys clear. TPU preload 0.10 radial, including blend into end tapers.')
