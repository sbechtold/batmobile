"""Exact intersections in chassis coordinates using solid STEP inputs."""
from build import *
c=cq.importers.importStep(str(D/'Batmobile-V30-chassis.step'))
assert c.val().isValid() and len(c.solids().vals())==1
def check(label,solid):
 v=sum(i.Volume() for i in c.intersect(solid).solids().vals())
 print(label,round(v,7),'mm3',flush=True)
 assert v<.00001
def bore(x,r):
 return cq.Workplane('XZ').center(x,13 if x<0 else 15.125).circle(r).extrude(104).translate((0,52,0))
for x,r in [(-72.12,2.75),(66.88,2.6)]:
 check(f'Bearing X{x} nominal',bore(x,r))
 for s in [-1,1]:
  y=26 if x<0 else 31
  check(f'Tire X{x} side {s}',bore(x,13.20 if x<0 else 15.325).intersect(box(x,s*(y+8),-1,34,16.4,34)))
for x,y in mounts:
 check(f'Head and shaft {x} {y}',pin(x,y,3.1,4,2).union(pin(x,y,5.1,2,6)))
print('Floor 3.5, counterbore 2.1, head inset .1, projection 4.6, tip reserve .75 mm')
check('Battery',box(22,0,6.5,51,26,17))
check('Switch actuator',box(80,0,1,10.5,6,6))
check('Can',cq.Workplane('YZ').center(3,22).circle(12).extrude(33.5).translate((-45,0,0)))
g=cq.importers.importStep(str(P.parent/'rev5/out/front-drive-compound-gear-test.step'))
print('Compound STEP coordinates',g.val().Center(),flush=True)
for dz in [0,2,5,12]:
 check(f'Compound lift {dz}',g.translate((0,0,lift+dz)))
