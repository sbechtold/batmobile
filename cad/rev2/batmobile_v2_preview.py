"""Exterior design study, in mm. Actual CAD B-rep solid geometry.
Front = negative X. For finalization adapt chassis outline and hollow mounting features.
Run with CadQuery 2.7. Output component preview meshes for rendering.
"""
import cadquery as cq, math, time
from cadquery import Vector
from pathlib import Path
OUT=Path(__file__).resolve().parent
# Fixed mechanical requirements retained from V1, including nominal tracks.
L=260; WB=150; XF=-75; XR=75; ZF=10; ZR=15.125
FRONT_OD=20; REAR_OD=30.25; FRONT_W=12; REAR_W=16; TRACK_F=68; TRACK_R=84
GROUND=3; BASE=3.5; SEAM=GROUND+BASE; WALL=2
M2_HEAD_D=4.3; M2_HEAD_H=2.1; M2_CLEAR=2.3
M2_LENGTH=6; AXLE_BORE=5.2
def V(p): return Vector(*p)
def spline(pts): return cq.Edge.makeSpline([V(p) for p in pts])
def line(a,b): return cq.Edge.makeLine(V(a),V(b))
def section(x,w,zs):
    # smooth body cross section: top center, hood shoulder, fender crown,
    # outer fender and rocker, with constant flat mating plane.
    # Positive side coords from center outwards, surface goes under near the rocker.
    fractions=[0,.25,.48,.66,.81,.94,1.0,.985,.91,.83]
    p=[(x,f*w,z) for f,z in zip(fractions,zs+[SEAM+4.0,SEAM+1.4,SEAM])]
    p=[(x,-y,z) for x,y,z in p[:0:-1]]+p
    return cq.Wire.assembleEdges([spline(p),line(p[-1],p[0])])
def loft(wires,ruled=False):
    return cq.Solid.makeLoft(wires,ruled)
def cylinder(r,length,origin,direction):
    return cq.Solid.makeCylinder(r,length,V(origin),V(direction))
def box(x0,x1,y0,y1,z0,z1):
    return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,V((x0,y0,z0)))
def check(name,s):
    print(name,s.isValid(),len(s.Solids()),round(s.Volume(),1),flush=True);return s
# X, half width, Z heights across hood and fenders.
# Sculpted long low front with two distinct bulging fender crests; pinched waist,
# large rear shoulders. Height of the central hood remains well below the fenders.
ROWS=[
(-126,13,[18,18,17.6,16,14,12,10.4]),
(-122,25,[20.5,20.3,19.3,18,16.8,14.5,12]),
(-116,37,[22.6,22,20.4,20,20.6,19,14.0]),
(-107,43,[24.0,23.6,21.5,23.4,26.4,24.3,17]),
(-95,46.5,[24.9,24.5,23.1,27.2,31.0,28.8,19.5]),
(-80,47.5,[25.5,25.3,23.7,29.0,33.0,30,19.8]),
(-65,46,[26,25.4,23.8,28.0,31.8,29.5,19.2]),
(-51,42,[26.8,26.0,24.0,26.2,28.5,25.8,17.3]),
(-37,38.3,[27.5,26.6,24.5,24.5,25.2,22.2,15.2]),
(-22,36.7,[28.1,27.4,25.0,23.4,23.5,21.3,14.2]),
(-6,38,[28.5,28.0,25.5,23.5,23.2,21.8,14.7]),
(13,43,[29.4,28.7,27.5,25.6,26.5,24.8,16]),
(31,48,[30.0,29.8,28.4,29.3,32.2,29.5,18.2]),
(48,50.5,[30.8,30.0,29.6,33.5,36.3,33.2,21]),
(65,51.4,[31.5,31,31,35.7,37.6,34.8,22.7]),
(80,51.0,[31.2,30.5,31.0,35.8,37.9,35.2,22.7]),
(96,50,[30.3,29.9,30.5,34.5,36.0,34.3,21.5]),
(110,48.0,[29,28.4,29.0,32.5,34,32.0,20.0]),
(120,44.5,[27.5,27.2,27.7,30.0,31.6,30.0,19.0]),
(126,39,[25.9,25.8,26.4,27.7,28.5,27,17.8]),
(128,32,[24.8,24.9,25.0,25.8,26.4,25.0,16.7]),
]
# Use a continuous cross-section surface. Separate physical canopy, scoop details, turbine housing.
def body():
    return check('main smooth envelope',loft([section(x,w,zs) for x,w,zs in ROWS]))
def ellipse_wire_x(x,cy,cz,ry,rz):
    # cross section in YZ plane (the normal is X)
    return cq.Wire.makeEllipse(ry,rz,V((x,cy,cz)),V((1,0,0)),V((0,1,0)))
def ellipse_loft(rows):
    return loft([ellipse_wire_x(*row) for row in rows])
def cut_arch(body):
    # Closely fit actual tires. Slight extension down from axle to the rocker.
    for x,z,rad,inside in [(XF,ZF,11.8,TRACK_F/2-FRONT_W/2),(XR,ZR,16.9,TRACK_R/2-REAR_W/2)]:
        for side in [-1,1]:
            y=side*(inside-1.4)
            tool=cylinder(rad,36,(x,y,z),(0,side,0))
            body=body.cut(tool).cut(box(x-rad,x+rad,min(y,side*66),max(y,side*66),-1,z))
    return check('wheel arches',body)
def canopy():
    # The original sliding cockpit sits behind the hood, with swept windshield and long tapered back.
    # Elliptical cross sections produce curvature rather than facets.
    rows=[(-21,0,29,7,1.7),(-15,0,30.0,12.0,3.1),(-5,0,33.0,15.2,7.0),
          (5,0,36.0,17.8,11.5),(18,0,37.8,19.6,14.3),(30,0,37.6,19.0,14.0),
          (42,0,35.9,17.0,11.8),(55,0,33.0,13.5,6.4),(65,0,30.5,8.2,2.0)]
    wires=[]
    for x,cy,cz,w,h in rows:
        t=cz+h; b=min(cz-h,28.0)
        d=t-b
        pp=[(x,0,t),(x,.45*w,t-.035*d),(x,.72*w,t-.15*d),(x,.94*w,t-.40*d),(x,w,b+.12*d),(x,.91*w,b)]
        pts=[(xx,-yy,zz) for xx,yy,zz in pp[:0:-1]]+pp
        wires.append(cq.Wire.assembleEdges([spline(pts),line(pts[-1],pts[0])]))
    return check('canopy',loft(wires)),rows
def fin(side):
    # Sculpted thin vertical bat-fin with sweeping rise and concave trailing profile.
    # Upper crest rises rearwards, integrated into the rear wheel haunch. Tail tip is at x=128.
    rows=[(34,37.8,28.6,30.8,1.9,.55),(44,39.5,30.1,33.3,3.1,.75),
          (59,41.6,31.0,36.5,3.9,.85),(75,43.0,31.4,39.2,4.1,.9),
          (89,43.7,31.0,42.4,4.2,.95),(102,44.0,30.4,47.0,3.8,.8),
          (114,44.1,29.5,48.0,3.1,.68),(120,44.3,31.9,49.8,2.3,.55),
          (125,44.5,40.0,51.2,1.35,.35),(128.5,44.7,50.2,52.0,.32,.15)]
    wires=[]
    for x,y,b,t,wb,wt in rows:
        y*=side; 
        pts=[(x,y-wb,b),(x,y-wb*.85,b+(t-b)*.22),(x,y-wt,t-.55),
             (x,y,t),(x,y+wt,t-.55),(x,y+wb*.85,b+(t-b)*.22),(x,y+wb,b)]
        wires.append(cq.Wire.assembleEdges([spline(pts),line(pts[-1],pts[0])]))
    return check('fin '+str(side),loft(wires))
def ring_axis_x(x0,length,outer,inner,cz=18,cy=0,direction=1):
    return cylinder(outer,length,(x0,cy,cz),(direction,0,0)).cut(cylinder(inner,length+.2,(x0-.1*direction,cy,cz),(direction,0,0)))
def nozzle():
    # Original central turbine inlet: big circular lip, deep throat, axial spinner.
    # Outside housing flares back into the body. Black shell around metallic inlet.
    housing=ellipse_loft([(-129.9,0,18.3,9.8,9.8),(-127,0,18.3,11.7,11.7),(-122,0,18.2,12.7,10.7),(-115,0,18.8,13.6,8.7),(-106,0,19.0,14.2,5.4),(-94,0,20.0,14,3.5)])
    throat=cylinder(8.0,15.5,(-130.1,0,18.3),(1,0,0))
    return housing.cut(throat),throat
def exhaust():
    # Characteristic oversized central rear jet outlet, with concentric rim and smaller satellite ports.
    housing=ellipse_loft([(110,0,18,13.3,10.2),(120,0,18,12.7,10.9),(129.9,0,18,11.4,10.7)])
    hole=cylinder(8.5,13,(130.1,0,18),(-1,0,0))
    return housing.cut(hole),hole
def scoop(side):
    # Long sculpted side engine scoop ahead of rear wheels, open near its rear edge.
    # The tubing/mechanical grille is embedded in an inset pocket.
    rows=[(-27,side*31,15.5,2.7,2.6),(-12,side*33,16.3,4.3,4.0),
          (5,side*36,17.9,5.6,5.2),(20,side*41,19.8,6.3,6.3),
          (36,side*44.3,21.5,6.0,7.1),(44,side*44.4,22.0,4.8,6.2)]
    outer=ellipse_loft(rows)
    cut=ellipse_loft([(-10,side*36.5,16,2,2),(5,side*39.3,17.5,3.3,3.5),(20,side*44,19.5,4.4,4.9),(32,side*47.2,21,4.7,5.4),(44,side*49.0,22,4.5,5.7),(46,side*50,22,3,4)])
    return check('scoop '+str(side),outer.cut(cut)),cut
def save(shape,name):
    cq.exporters.export(shape,str(OUT/(name+'.stl')),tolerance=.055,angularTolerance=.10)
    # Save preview B-rep source in scratch, final package is intentionally deferred.
    if name in ['shell','canopy','fin_left','fin_right']:
        cq.exporters.export(shape,str(OUT/(name+'.step')))
def main():
    base=body()
    base=cut_arch(base)
    print('start details',flush=True)
    ns,nh=nozzle(); es,eh=exhaust()
    base=base.fuse(ns).cut(nh);base=base.fuse(es).cut(eh)
    for s in (-1,1):
        sc,cut=scoop(s)
        base=base.fuse(sc).cut(cut)
    check('shell appearance solid',base)
    save(base,'shell')
    can,rows=canopy();save(can,'canopy')
    for s,name in [(-1,'fin_left'),(1,'fin_right')]:save(fin(s),name)
    for name,x,z,od,w,t in [('front',XF,ZF,FRONT_OD,FRONT_W,TRACK_F),('rear',XR,ZR,REAR_OD,REAR_W,TRACK_R)]:
        for s in (-1,1):
            save(cylinder(od/2,w,(x,s*t/2-w/2,z),(0,1,0)),name+str(s))
    print('finished appearance solids',flush=True)
if __name__=='__main__':main()
