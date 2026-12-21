"""Check assembly using the exported STEP files and swept bearing envelopes."""
from build import *
from math import sqrt
def clear(a,b,label):
    v=a.intersect(b).Volume()
    if v>1e-5: raise ValueError(label,v)
def side(x,y,z,r,h):
    return pin(x,y,z,r,h,(0,1,0))
plate=read('print/snap/chassis.step')
cap=read(OUT/'bearing-cap-x4.step').translate((0,0,-WIDTH/2)).rotate((0,0,0),(1,0,0),-90)
compound=read('print/wide10/compound-wide-10T.step').translate((0,0,3))
import runpy
snap=runpy.run_path('cad/snap/build.py')
cover=cq.Compound.makeCompound([snap['install'](read('print/snap/compound-cap-x2.step'),x) for x in snap['XS']])
print('Cover',cover.Center())
gear=read('print/wide10/bi-cone-wide-18T.step').rotate((0,0,0),(1,0,0),90).translate((-72.12,5.698390243295,13))
clear(gear,plate,'gear')
clear(compound,plate,'compound')
clear(cover,plate,'cover')
for x,z,cy,pad,L in stations:
    name=('front' if x<0 else 'rear')+f'-axle-{L}-x1'
    shaft=read(OUT/(name+'.step')).rotate((0,0,0),(0,0,1),90).translate((x,-L/2,z-2))
    if x<0:
        clear(gear,shaft,'gear fit')
        clear(shaft,pin(x,LOCK,z+1,1,3),'M2x3 tip')
        clear(gear,pin(x,LOCK,z+1,.82,3.4),'gear pilot')
        for a,b,r,R in [(-2.70161,-1.64161,4.29,6.33),(-1.64161,.89839,6.33,4.11)]:
            clear(plate,cq.Solid.makeCone(r,R,b-a,(x,a,z),(0,1,0)),'tooth sweep')
        clear(plate,side(x,.898,z,4.36,4.81),'hub sweep')
    clear(plate,shaft,'shaft')
    for s in [-1,1]:
        y=cy*s
        block=cap.translate((x,y,z))
        for obj in (plate,shaft,compound,cover,gear):
            clear(block,obj,'cap')
        for dx in (-SCREW,SCREW):
            clear(plate,pin(x+dx,y,z-4,.82,4),'pilot')
            clear(block,pin(x+dx,y,z,1,4),'M2')
            for obj in (gear,cover,compound,plate):
                clear(obj,pin(x+dx,y,z+4,2,2),'head')
        # Complete revolution and vertical installation. The straight drop
        # envelope includes both the centerline and the upper half of each shaft.
        for start,end,r in [(-L/2,-cy-GROOVE/2,4/sqrt(3)),(-cy-GROOVE/2,-cy+GROOVE/2,1.8),(-cy+GROOVE/2,cy-GROOVE/2,4/sqrt(3)),(cy-GROOVE/2,cy+GROOVE/2,1.8),(cy+GROOVE/2,L/2,4/sqrt(3))]:
            rot=side(x,start,z,r,end-start)
            clear(plate,rot,'rotation')
            clear(block,rot,'cap sweep')
            clear(plate,box(x,(end+start)/2,z,2*r,end-start,24),'drop')
        print(name,y,'cap, pilots, rotation and drop pass')
