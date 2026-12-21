"""V30 chassis and shell mating tools in assembly mm."""
from pathlib import Path
import cadquery as cq,sys
P=Path(__file__).resolve().parent; D=Path('build/m30');D.mkdir(exist_ok=True,parents=True)
lift=3.0
def box(x,y,z,l,w,h):
 return cq.Workplane().box(l,w,h,centered=(True,True,False)).translate((x,y,z))
def pin(x,y,z,d,h):
 return cq.Workplane().circle(d/2).extrude(h).translate((x,y,z))
def save(p,n):
 assert p.val().isValid(),n
 print(n,len(p.solids().vals()),p.val().Volume(),flush=True)
 cq.exporters.export(p,str(D/(n+'.stl')),tolerance=.012,angularTolerance=.065)
def outline(a,z,h,gap=0):
 pts=a+[(x,-y) for x,y in a[::-1]]
 w=cq.Workplane().polyline(pts).close()
 if gap:w=w.offset2D(gap,kind='intersection')
 return w.extrude(h).translate((0,0,z))
plate=[(-87,13),(-89,16),(-99.5,19),(-99.5,27.5),(-91,27.5),(-86,20),(-55,20),(-48,25),(51,25),(56,23),(80,23),(86,28),(98,28),(98,14)]
# Avoid collinear seam vertices.
plate=plate[:-1]
outer=[(-89.65,12.4),(-92,14.8),(-103,18.5),(-103,30),(-90,31),(-88,25),(-56,25),(-53,34),(-44,33),(-30,30),(0,29),(25,33),(44,41),(50,41),(51,30),(83,30),(84,41),(100,39),(101,30)]
mounts=[(x,y) for x in (-95,91) for y in (-23,23)]
def tools():
 # Outer rails support the shell and wrap around the insert stations.
 rails=outline(outer,3,5.45).cut(outline(plate,2,13,.25))
 shelf=outline(outer,6.5,1.6).cut(outline(plate,6,4,-1.65))
 # Leave the motor and battery uprights room to enter.
 shelf=shelf.cut(box(-28,0,6,38,49.6,6)).cut(box(22,0,6,60,44,6))
 rails=rails.union(shelf)
 for x,y in mounts:
  rails=rails.union(pin(x,y,6.5,8.6,2.45))
  rails=rails.cut(pin(x,y,6.3,3.2,3.45)).cut(pin(x,y,6.3,2.3,5.55))
 # Reopen any old bottom surfaces inside the recess and trim new insert seats.
 cut=outline(plate,1,5.5,.25)
 for x,y in mounts:cut=cut.union(pin(x,y,6,3.2,3.75)).union(pin(x,y,6,2.3,5.85))
 for x,inner in [(-72.12,25.3),(66.88,30.45)]:
  Z,R=(13.,14.25) if x<0 else (15.125,16.35)
  for y0,y1,r in [(-54,54,3.65),(-54,-inner,R),(inner,54,R)]:
   # Lower half of wheel and shaft envelopes stays open during vertical removal.
   slot=cq.Workplane('XZ').moveTo(x-r,0).lineTo(x+r,0).lineTo(x+r,Z).threePointArc((x,Z+r),(x-r,Z)).close().extrude(y1-y0).translate((0,y1,0))
   cut=cut.union(slot)
 save(rails,'rails');save(cut,'pocket')
def chassis():
 old=cq.importers.importStep(str(next((P.parent/'rev7/front-bore-v14').glob('batmobile*.step'))))
 c=outline(plate,3,3.5)
 for x,y in mounts:c=c.cut(pin(x,y,2.9,2.3,4)).cut(pin(x,y,2.9,4.3,2.2))
 c=c.cut(box(80,0,2,11.2,6.4,5))
 for x in (72.5,87.5):c=c.cut(pin(x,0,2,1.65,5))
 top=[]
 for solid in old.intersect(box(0,0,6.5,245,110,40)).solids().vals():
  p=cq.Workplane(obj=solid)
  if solid.BoundingBox().xmax<0:
   p=p.translate((0,0,lift))
  c=c.union(p) if solid.BoundingBox().xmax>=0 else c
  if solid.BoundingBox().xmax<0: top.append(p)
 # Lift the drive on full bearing plinths. Leave both gear sweeps open.
 for x,y,l,w in [(-39,3,8,42),(-15,3,9,42),(-72.12,11,18,10),(-72.12,-11,18,10),(-63.3,-4.80161,6.5,18.5),(-52.2,-4.80161,6.5,18.5)]:
  c=c.union(box(x,y,6.4,l,w,3.1))
 c=c.cut(box(-57.5,-4.80161,5,7.2,15.2,5))
 c=c.cut(box(-72.12,-.9,5.875,13.4,7,4))
 c=c.cut(box(-67.7,-5.4,7.875,4.3,8.1,2))
 for p in top:c=c.union(p)
 save(c,'chassis');assert len(c.solids().vals())==1
 cq.exporters.export(c,str(D/'Batmobile-V30-chassis.step'))
 save(c.translate((0,0,-3)),'Batmobile-V30-chassis')
if __name__=='__main__':
 tools()
 chassis()
