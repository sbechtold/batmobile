"""Static CAD checks of the matched set. Does not simulate tooth contact."""
import cadquery as cq
from math import sqrt

def read(name):
    return cq.importers.importStep(name).val()
def part(name):
    return read('print/hex-b/'+name+'.step')
def pin(r,y,h,x=-72.12,z=13):
    return cq.Solid.makeCylinder(r,h,(x,y,z),(0,1,0))
def clear(a,b):
    assert a.intersect(b).Volume()<1e-5
def place(p,y,x=-72.12,z=13,sign=1):
    return p.rotate((0,0,0),(1,0,0),-90*sign).translate((x,y,z))

plate = read('print/direct-m2/Batmobile-Chassis-M2.step')
compound = read('cad/rev5/out/front-drive-compound-gear-test.step').translate((0,0,3))
rim = part('rim-x4')
for name,x,z,half,seat,edge in [('front',-72.12,13,38,26,16),('rear',66.88,15.125,43,31,19)]:
    shaft = part(f'{name}-axle-{2*half}-x1')
    shaft = shaft.rotate((0,0,0),(0,0,1),90).translate((x,-half,z-2))
    clear(plate,pin(4/sqrt(3),-half,2*half,x,z))
    for s in [-1,1]:
        wheel = place(rim,seat*s,x,z,s)
        tube = place(part(name+'-outer-x2'),(edge+.25)*s,x,z,s)
        for obj in (tube,wheel):
            clear(obj,shaft)
            clear(obj,plate)
        clear(tube,wheel)
        clear(plate,pin(3.6,edge if s>0 else -seat,seat-edge,x,z))
        # Probe clearance for unthreaded shank and head, and the pilot core.
        for r,a,b,target in [(2,13.7,15.7,wheel),(1,7.7,13.7,wheel),(.82,7.7,12,shaft)]:
            clear(target,pin(r,seat+a if s>0 else -seat-b,b-a,x,z))
        assert abs(tube.BoundingBox().ylen-(seat-edge-.25))<.001
    if name=='front':
        drive = shaft
    print(name,'track',2*(seat+8),'screw engagement 4.3, head recess 0.3',flush=True)

gear = place(part('front-bicone-x1'),5.698390243295,sign=-1)
washer = place(part('gear-thrust-x1'),-5.76145991218)
clear(gear,drive)
clear(gear,plate)
clear(washer,drive)
clear(gear,washer)
for fixed in (plate,compound):
    for envelope in [pin(3.35,-5.99,3.39),pin(4.35,.65,5.34),
                     cq.Solid.makeCylinder(1.4,20,(-72.12,3.84839,17),(0,0,1))]:
        clear(fixed,envelope)
# The radial pilot aims up at an axle flat. Include driver entry.
clear(gear,cq.Solid.makeCylinder(.82,4,(-72.12,3.848390243295,15),(0,0,1)))
print('Gear hub and washer clear. Upper access for set screw. End gaps',
      washer.BoundingBox().ymin+6,6-gear.BoundingBox().ymax)
