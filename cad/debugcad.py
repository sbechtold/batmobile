"""Parametric CadQuery 2.7 model, millimeters. X nose->tail, Y transverse, Z up.
Run python batmobile_cad.py to regenerate STL and STEP in the same folder.
Wheel/axle/insert/motor defaults are provisional; review README before printing.
"""
from pathlib import Path
import math, json
import cadquery as cq
from cadquery import Vector
OUT=Path(__file__).resolve().parent
# EDIT THESE PARAMETERS
LENGTH=260.0
WIDTH=100.0
WHEELBASE=150.0
FRONT_OD=20.0
REAR_OD=30.25
FRONT_WHEEL_WIDTH=12.0
REAR_WHEEL_WIDTH=16.0
FRONT_AXLE_LENGTH=80.0
REAR_AXLE_LENGTH=96.0
FRONT_TRACK=68.0 # wheel center to center
REAR_TRACK=84.0
GROUND=3.0
BASE_T=3.5
WALL=2.0
AXLE_BORE=5.2
SCREW_HEAD_D=4.3
SCREW_HEAD_DEPTH=2.1
SCREW_CLEAR=2.3
SCREW_LENGTH=6.0
INSERT_D=3.2 # actual insert pilot bore per manufacturer, NOT insert outside diameter
INSERT_LENGTH=3.0
BOSS_D=7.0
MOTOR_LENGTH=26.0
MOTOR_WIDTH=14.0
MOTOR_CX=36.0
MOTOR_CY=0.0
XF,XR=-WHEELBASE/2,WHEELBASE/2
ZF,ZR=FRONT_OD/2,REAR_OD/2
ZBASE=GROUND+BASE_T
F_IN=FRONT_TRACK/2-FRONT_WHEEL_WIDTH/2
R_IN=REAR_TRACK/2-REAR_WHEEL_WIDTH/2
MOUNTS=[(-110,-15),(-110,15),(110,-22),(110,22)]
# Cross sections: X, half width at belt, outer roof Z, shoulder Z.
# A sculpted wedge with inset lower sill, broad rear haunches and a raised cowl.
SECTIONS=[(-129,10,19,15),(-125,19,23,18),(-119,30,25,20),(-110,36,26,21),
(-96,40,29,24),(-82,43,31,26),(-67,42,31,26),(-50,38,29,23),(-28,35,29,23),
(-5,36,31,25),(18,42,34,28),(40,46,36,30),(58,49,36,30),
(75,50,36,31),(92,49,35,30),(108,44,33,27),(120,35,29,23),(129,23,25,20)]
# Body length and width scale around the origin; wheelbase independently editable.
SX=LENGTH/260; SY=WIDTH/100
def box(x0,x1,y0,y1,z0,z1):
    return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,Vector(x0,y0,z0))
def cyl(r,h,x,y,z,axis=(0,0,1)):
    return cq.Solid.makeCylinder(r,h,Vector(x,y,z),Vector(*axis))
def polywire(points):
    return cq.Wire.makePolygon([Vector(*p) for p in points],close=True)
def loft(wires, ruled=True):
    return cq.Solid.makeLoft(wires,ruled)
def hull_section(x,w,roof,shoulder,inner=False):
    # nested profiles, bottom at seam; inner goes below seam to open the shell
    z=ZBASE
    if not inner:
        coords=[(-.80*w,z),(-.97*w,z+5),(-w,shoulder-3),(-.89*w,shoulder),(-.65*w,roof-2),(-.25*w,roof),( .25*w,roof),(.65*w,roof-2),(.89*w,shoulder),(w,shoulder-3),(.97*w,z+5),(.80*w,z)]
    else:
        w=w-WALL
        roof-=WALL; shoulder-=WALL
        coords=[(-.80*w, z-4),(-.97*w,z+5),(-w,shoulder-3),(-.89*w,shoulder),(-.65*w,roof-2),(-.25*w,roof),(.25*w,roof),(.65*w,roof-2),(.89*w,shoulder),(w,shoulder-3),(.97*w,z+5),(.80*w,z-4)]
    return polywire([(x,y,zz) for y,zz in coords])
def body_hull(inner=False):
    rows=[(x*SX,w*SY,r,s) for x,w,r,s in SECTIONS]
    if inner:
        rows=[(max(-129*SX+WALL,x) if i==0 else min(129*SX-WALL,x) if i==len(rows)-1 else x,w,r,s) for i,(x,w,r,s) in enumerate(rows)]
    return loft([hull_section(*r,inner=inner) for r in rows])
def canopy(inner=False):
    # Faceted cockpit with sloped windshield and tapering rear.
    rows=[(-40,13,29,31),(-28,18,28,39),(-12,20,29,51),(10,20,30,53),(27,17,31,48),(43,12,32,36),(49,8,32,34)]
    if inner:
        rows=[(x+(2 if i==0 else -2 if i==len(rows)-1 else 0),w-2,b-4,t-2) for i,(x,w,b,t) in enumerate(rows)]
    wires=[]
    for x,w,b,t in rows:
        w*=SY
        wires.append(polywire([(x*SX,y,z) for y,z in [(-w,b),(-w*.91,b+(t-b)*.45),(-w*.67,t-1),(-w*.33,t),(w*.33,t),(w*.67,t-1),(w*.91,b+(t-b)*.45),(w,b)]]))
    return loft(wires)
def fin(side):
    # Tapered swept gothic tail fins; base intersects the rear haunch.
    shape=[(40,29),(57,33),(76,40),(105,48),(123,60),(119,43),(128,35),(123,26),(95,27),(55,27)]
    wires=[]
    for y,fac in [(side*34*SY,1),(side*38*SY,.93),(side*39.4*SY,.82)]:
        wires.append(polywire([(x*SX,y,29+(z-29)*fac) for x,z in shape]))
    return loft(wires)
def arch_tool(x,z,r,inner):
    # Only cut outboard body areas; do not slice the central shell.
    tools=[]
    for side in (-1,1):
        start=side*(inner-1.35)
        tools += [cyl(r,WIDTH/2+12-inner,x,start,z,(0,side,0)),
                  box(x-r,x+r, min(start,side*(WIDTH/2+10)),max(start,side*(WIDTH/2+10)),ZBASE-12,z)]
    return tools
def make_body():
    outer=body_hull().fuse(canopy()); print("hull+canopy",outer.isValid(),len(outer.Solids()),flush=True)
    # Fins and raised sculpted hood intake.
    for side in (-1,1):
        outer=outer.fuse(fin(side)); print("fin",side,outer.isValid(),len(outer.Solids()),flush=True)
    # Front turbine ring along X, projecting to the 260-mm overall envelope.
    intake=cyl(9.0,7.0,-LENGTH/2,0,19,(1,0,0)).cut(cyl(5.8,4.4,-LENGTH/2-.1,0,19,(1,0,0)))
    outer=outer.fuse(intake); print("intake",outer.isValid(),len(outer.Solids()),flush=True)
    # Rear turbine collar inside length envelope.
    nozzle=cyl(9,6,LENGTH/2-6,0,17,(1,0,0)).cut(cyl(5.7,3.5,LENGTH/2-3.3,0,17,(1,0,0)))
    outer=outer.fuse(nozzle); print("nozzle",outer.isValid(),len(outer.Solids()),flush=True)
    # Raised forward hood spines, each tapering to the cockpit, no separate bits.
    for s in (-1,1):
        rows=[(-111,12,24.0,25.8,2.4),(-92,14,27,30.8,3.2),(-65,14,28,32.4,3.5),(-44,14,26,30,2.8),(-34,13,26,28.6,1.2)]
        ws=[polywire([(x*SX,(s*y+d)*SY,z) for d,z in [(-w,b),(-w,t-.6),(0,t),(w,t-.6),(w,b)]]) for x,y,b,t,w in rows]
        outer=outer.fuse(loft(ws)); print("spine",s,outer.isValid(),len(outer.Solids()),flush=True)
    cavity=body_hull(True).fuse(canopy(True))
    body=outer.cut(cavity); print("cavity",cavity.isValid(),body.isValid(),len(body.Solids()),flush=True)
    # Wheel openings.
    for x,z,r,inside in [(XF,ZF,FRONT_OD/2+1.5,F_IN),(XR,ZR,REAR_OD/2+1.5,R_IN)]:
        for tool in arch_tool(x,z,r,inside):
            body=body.cut(tool); print("arch",x,body.isValid(),len(body.Solids()),flush=True)
    # Integrated blind bosses, touching the shell roof (not poking through).
    for x,y in MOUNTS:
        # At these local cross-section positions shell top is ~24 and 30.
        top=24.8 if x<0 else 31.0
        post=cyl(BOSS_D/2,top-ZBASE,x,y,ZBASE)
        body=body.fuse(post); print("post",x,y,body.isValid(),len(body.Solids()),flush=True)
        body=body.cut(cyl(INSERT_D/2,INSERT_LENGTH+.2,x,y,ZBASE-.05))
        body=body.cut(cyl(1.15,max(SCREW_LENGTH-(BASE_T-SCREW_HEAD_DEPTH)+.6,INSERT_LENGTH+.3),x,y,ZBASE-.05))
    print("preclean",body.isValid(),flush=True); return body.clean()
def floor_wire():
    # Chassis follows the shell but narrows between the tires.
    Wf=min(F_IN-1.1,26.5); Wr=min(R_IN-1.1,32.0)
    outline=[(-127,7),(-120,20),(-110,26),(-99,31),(-91,Wf),(-59,Wf),(-48,29),(-22,27),(8,28),(36,33),(55,Wr),(94,Wr),(107,32),(119,25),(127,15)]
    return [ (x*SX,y if -91<=x<=-59 or 55<=x<=94 else y*SY) for x,y in outline]
def screw_cut(shape,x,y):
    return shape.cut(cyl(SCREW_HEAD_D/2,SCREW_HEAD_DEPTH+.03,x,y,GROUND-.03)).cut(cyl(SCREW_CLEAR/2,BASE_T+.1,x,y,GROUND-.05))
def mount_holes():
    return [(MOTOR_CX-13,MOTOR_CY-12),(MOTOR_CX+13,MOTOR_CY+12)]
def support(x,y,z,bore=AXLE_BORE):
    # 10mm long in X, 7mm thick along axle; continuous foot on base.
    a=box(x-5,x+5,y-3.5,y+3.5,ZBASE-.15,z)
    a=a.fuse(cyl(5,7,x,y-3.5,z,(0,1,0)))
    return a.cut(cyl(bore/2,8,x,y-4,z,(0,1,0)))
def make_chassis():
    a=floor_wire()
    pts=[(x,-y) for x,y in a]+[(x,y) for x,y in reversed(a)]
    plate=cq.Workplane('XY').workplane(offset=GROUND).polyline(pts).close().extrude(BASE_T).val()
    # Inline gear clearance, 26x12 mm, accepts gears to approx. 22 mm OD.
    plate=plate.cut(box(XR-13,XR+13,-6,6,GROUND-.1,ZBASE+.1))
    for x,z,y in [(XF,ZF,min(F_IN-6,21)),(XR,ZR,min(R_IN-6,27))]:
        for side in (-1,1): plate=plate.fuse(support(x,y*side,z))
    for x,y in MOUNTS: plate=screw_cut(plate,x,y)
    for x,y in mount_holes(): plate=screw_cut(plate,x,y)
    # Battery tie slots, in the central bay.
    for y in (-20,20): plate=plate.cut(box(-27,-7,y-1.5,y+1.5,GROUND-.15,ZBASE+.15))
    return plate.clean()
def make_motor_plate():
    cx,cy=MOTOR_CX,MOTOR_CY
    px=max(MOTOR_LENGTH/2+6,17); py=max(MOTOR_WIDTH/2+9,16)
    a=box(cx-px,cx+px,cy-py,cy+py,ZBASE,ZBASE+2.5)
    for x,y in mount_holes(): a=a.cut(cyl(1.2,3,x,y,ZBASE-.1))
    for dy in (-MOTOR_WIDTH/2-2.2,MOTOR_WIDTH/2+2.2):
        for dx in (-MOTOR_LENGTH/3,MOTOR_LENGTH/3):
            a=a.cut(box(cx+dx-3,cx+dx+3,cy+dy-1.4,cy+dy+1.4,ZBASE-.1,ZBASE+2.6))
    # Two shallow side rails to restrain a rectangular motor, use zip ties.
    for s in (-1,1):
        y=cy+s*(MOTOR_WIDTH/2+.35)
        a=a.fuse(box(cx-MOTOR_LENGTH/2,cx+MOTOR_LENGTH/2,y-1,y+1,ZBASE+2.4,ZBASE+5.5))
    return a.clean()
def make_axle_test():
    a=box(-17,17,-5,5,0,3.5)
    for i,d in enumerate([5.0,AXLE_BORE,5.4]):
        x=-11+i*11
        post=box(x-4,x+4,-3.5,3.5,3.4,8)
        post=post.fuse(cyl(4,7,x,-3.5,8,(0,1,0))).cut(cyl(d/2,8,x,-4,8,(0,1,0)))
        a=a.fuse(post)
    return a.clean()
def make_screw_test():
    a=box(-10,10,-8,8,GROUND,ZBASE)
    a=screw_cut(a,0,0).translate((0,0,-GROUND))
    b=box(13,25,-6,6,0,2)
    b=b.fuse(cyl(BOSS_D/2,8,19,0,1.9))
    # Hole from top so this part can be printed upright without supports.
    b=b.cut(cyl(INSERT_D/2,INSERT_LENGTH+.2,19,0,10,(0,0,-1)))
    b=b.cut(cyl(1.15,SCREW_LENGTH-(BASE_T-SCREW_HEAD_DEPTH)+.6,19,0,10,(0,0,-1)))
    return cq.Compound.makeCompound([a,b])
def stl(shape,name,flat=False):
    if flat: shape=shape.translate((0,0,-shape.BoundingBox().zmin))
    cq.exporters.export(shape,str(OUT/(name+'.stl')),tolerance=.08,angularTolerance=.12)
    cq.exporters.export(shape,str(OUT/(name+'.step')))
    return shape
def describe(a):
    b=a.BoundingBox()
    return dict(valid=a.isValid(),solids=len(a.Solids()),volume_mm3=round(a.Volume(),2),bounds_mm=[round(x,3) for x in (b.xlen,b.ylen,b.zlen)],zrange=[round(b.zmin,3),round(b.zmax,3)])
def main():
    body=make_body(); print('Body',describe(body),flush=True)
    chassis=make_chassis(); print('Chassis',describe(chassis),flush=True)
    motor=make_motor_plate(); axle=make_axle_test(); screw=make_screw_test()
    results={}
    for n,a in [('batmobile-body',body),('batmobile-chassis',chassis),('batmobile-motor-mount',motor),('batmobile-axle-test',axle),('batmobile-screw-test',screw)]:
        results[n]=describe(a); stl(a,n,True)
    results['body_chassis_intersection_mm3']=body.intersect(chassis).Volume()
    results['body_motor_mount_intersection_mm3']=body.intersect(motor).Volume()
    results['motor_mount_chassis_intersection_mm3']=motor.intersect(chassis).Volume()
    tires=[]
    for x,z,od,w,track in [(XF,ZF,FRONT_OD,FRONT_WHEEL_WIDTH,FRONT_TRACK),(XR,ZR,REAR_OD,REAR_WHEEL_WIDTH,REAR_TRACK)]:
        for s in (-1,1):
            wheel=cyl(od/2,w,x,s*track/2-w/2,z,(0,1,0))
            tires.append(wheel)
    results['wheel_body_intersections_mm3']=[round(body.intersect(w).Volume(),5) for w in tires]
    results['wheel_chassis_intersections_mm3']=[round(chassis.intersect(w).Volume(),5) for w in tires]
    results['axle_span_and_wheel_outer_width_mm']=[{'axle':FRONT_AXLE_LENGTH,'wheel_outer':FRONT_TRACK+FRONT_WHEEL_WIDTH},{'axle':REAR_AXLE_LENGTH,'wheel_outer':REAR_TRACK+REAR_WHEEL_WIDTH}]
    results['axle_height_offset_mm']=ZR-ZF
    assembly=cq.Assembly(name='Motorized gothic turbine car')
    assembly.add(body,name='Body shell',color=cq.Color(.12,.13,.16))
    assembly.add(chassis,name='Chassis',color=cq.Color(.34,.36,.40))
    assembly.add(motor,name='Motor mount',color=cq.Color(.65,.45,.20))
    assembly.save(str(OUT/'batmobile-assembly.step'))
    # Assembly-coordinate STL used only for preview, not deliverables.
    for i,w in enumerate(tires):
        cq.exporters.export(w,str(OUT/f'_wheel{i}.stl'))
    for n,a in [('body',body),('chassis',chassis),('mount',motor)]:
        cq.exporters.export(a,str(OUT/f'_{n}.stl'),tolerance=.08,angularTolerance=.12)
    (OUT/'validation.json').write_text(json.dumps(results,indent=2))
    print(json.dumps(results,indent=2),flush=True)
if __name__=='__main__': main()
