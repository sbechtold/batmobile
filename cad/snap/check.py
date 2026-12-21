from build import *
from math import hypot
plate=read(OUT/'chassis.step')
cap=read(OUT/'compound-cover-x1.step')
caps=install(cap)
shaft=read('print/wide10/compound-wide-10T.step').translate((0,0,3))
def check(a,b,label,minimum=0):
    v=a.intersect(b).Volume()
    gap=a.distance(b)
    print(label,round(gap,4),round(v,6),flush=True)
    assert v<1e-5 and gap>=minimum-1e-5,label
def axial(a,b,y,z,r):
    return pin(a,y,z,r,b-a,(1,0,0))
sweep=pin(-72.12,LOCK-2.2,13,hypot(6.35,2),4.4,(0,1,0))
check(sweep,shaft,'head to compound')
check(plate,caps,'seated cover')
check(caps,shaft,'journal',.24)
check(caps,axial(-60.55,-54.45,Y,13,6.733),'spur with axial float',.49)
check(caps,pin(-68.02,-13.2,17,2,2),'nearest axle screw',.5)
for x in XS:
    check(pin(x,SY,TOP-6,.82,4),plate,'pilot')
    check(pin(x,SY,TOP-6,1,6),caps,'clearance')
    head=pin(x,SY,TOP,2,2)
    check(head,shaft,'head to shaft')
    check(head,pin(-68.02,-13.2,17,2,2),'nearest axle cap screw')
for obj,name in [(plate,'plate'),(caps,'cover')]:
    for label,body in [
        ('lock',sweep),('can',axial(-45,-11.5,3,22,12) if name=='cover' else axial(-45,-44.95,3,22,12)),
        ('flange',axial(-49.75,-47.25,3,22,7.125)),('hub',axial(-54.5,-45,3,22,3.5)),
        ('pinion',axial(-60.5,-54.5,3,22,7.25)),
        ('spur',axial(-60.3,-54.7,Y,13,6.733))]:
        check(obj,body,name+' '+label,.4 if label=='lock' else 0)
for dz in range(9):
    assert shaft.translate((0,0,dz)).intersect(plate).Volume()<1e-5
    print("drop",dz,"clear")
