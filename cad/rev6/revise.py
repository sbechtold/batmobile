from pathlib import Path
import sys, math
import cadquery as cq
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'rev5'))
import build_drive as d
m=d.m
F=P/'out'
F.mkdir(exist_ok=True)
INS=3.2; DEPTH=3.25; BOSS=7.0
MOTOR_X=(-39,-15); MOTOR_D=24.; MOTOR_R=12.3
BAT_X=(6,38); BAT_W=26.; BAT_H=17.
SWX=80; SWY=0; SW_TOP=9.5; SW_SPACING=15
def box(*a):return d.box(*a)
def cyl(*a):return d.cyl(*a)
# machined through-holes and blind insert pilot with screw-tip relief.
def insert(p,x,y,top):
 return p.cut(cyl(x,y,top-DEPTH,INS,DEPTH+.1)).cut(cyl(x,y,top-4.6,2.3,4.7))
def feet(p,x,y,top,base=6.4,center=0):
 # cantilevered boss stays narrow near shell seam, expands above interior low ribs
 sign=1 if y>center else -1
 y0=center+sign*(13.2 if center else 14.0)
 mid=13.0 if center else 10.6
 hi=14.2 if center else 13.2
 pts=[(y0-0.9,base),(y0+0.9,base),(y0+0.9,mid),(y+3.5,hi),(y-3.5,hi),(y0-0.9,mid)]
 stem=cq.Workplane('YZ').workplane(offset=x-3.5).polyline(pts).close().extrude(7)
 return p.union(stem).union(cyl(x,y,hi-.05,BOSS,top-hi+.05))

MPAD=17.5; MOFF=17.0; BPAD=15.; BOFF=17.1
def chassis():
 p=d.chassis()
 # restore the motor/battery tie slots, then add bosses.
 for x in [-39,-17.5]:
  for y in [d.MY-13,d.MY+13]:p=p.union(box(x,y,3,5.65,2.85,3.5))
 for x in MOTOR_X:
  for y in [d.MY-MOFF,d.MY+MOFF]:
   p=feet(p,x,y,MPAD,center=d.MY)
   p=insert(p,x,y,MPAD)
 for x in BAT_X:
  for y in [-BOFF,BOFF]:
   p=p.union(box(x,y,3,5.65,2.85,3.5))
   p=feet(p,x,y,BPAD)
   p=insert(p,x,y,BPAD)
 # old underside switch well removed; switch flange now above floor.
 p=p.cut(box(SWX,0,6.5,24.2,12.2,7))
 p=p.union(box(SWX,0,3,24.2,12.2,3.5))
 p=p.union(box(SWX,0,6.4,23,10,SW_TOP-6.4))
 # slider travel slot only, switch body remains above chassis.
 p=p.cut(box(SWX,0,2.9,11.2,6.4,SW_TOP-2.8))
 for x in [SWX-SW_SPACING/2,SWX+SW_SPACING/2]:p=insert(p,x,0,SW_TOP).cut(cyl(x,0,SW_TOP-5.6,2.3,5.7))
 return p.clean()
# motor upper clamp: continuous half-round arc, two screw-down feet.
def motor_strap(x=0,clip=False):
 # center motor y=3, z=19. radius 12.3 with 2.5mm wall.
 y=d.MY; z=d.MZ; w=8
 a= d.cylx(x-w/2,y,z,MOTOR_R*2+5,w).cut(d.cylx(x-w/2-.1,y,z,MOTOR_R*2,w+.2))
 a=a.intersect(box(x,y,z,w+.2,40,16))
 for yy,sign in [(y-MOFF,-1),(y+MOFF,1)]:
  # solid continuous vertical heel connects arch ends to pad, outside motor sweep
  a=a.union(box(x,yy-sign*1.5,MPAD,w,8,3.0))
 a=a.cut(d.cylx(x-w/2-.1,y,z,MOTOR_R*2,w+.2))
 for yy in [y-MOFF,y+MOFF]:
  a=a.cut(cyl(x,yy,MPAD-.1,2.3,7))
  # clear driver and screw head above seat
  a=a.cut(cyl(x,yy,MPAD+3,4.4,20))
 if clip:a=a.intersect(box(x,y+20,MPAD-.1,w+.2,27,30.5-MPAD+.1))

 return a.clean()
# battery inverted U: slight contact gap .35 above battery top, feet at z10.
def battery_strap(x=0):
 w=8; z=6.5+BAT_H+.35; side=BAT_W/2+.4
 a=box(x,0,z,w,2*(side+2.6),2.5)
 for s in [-1,1]:
  a=a.union(box(x,s*(side+1.3),BPAD,w,2.6,z+2.5-BPAD))
  a=a.union(box(x,s*BOFF,BPAD,w,7,3))
  a=a.cut(cyl(x,s*BOFF,BPAD-.1,2.3,3.2))
  a=a.cut(cyl(x,s*BOFF,BPAD+3,4.4,15))
 return a.clean()
def save(p,n,sideways=False):
 assert p.val().isValid() and len(p.solids().vals())==1,n
 cq.exporters.export(p,str(F/(n+'-assembly.stl')),tolerance=.025,angularTolerance=.08)
 cq.exporters.export(p,str(F/(n+'.step')))
 if sideways:p=p.rotate((0,0,0),(0,1,0),90)
 bb=p.val().BoundingBox()
 p=p.translate((-(bb.xmin+bb.xmax)/2,-(bb.ymin+bb.ymax)/2,-bb.zmin))
 cq.exporters.export(p,str(F/(n+'.stl')),tolerance=.025,angularTolerance=.08)
 print(n, 'valid',p.val().Volume(),flush=True)
if __name__=='__main__':
 p=chassis()
 save(p,'batmobile-front-drive-chassis-v5')
 save(motor_strap(),'motor-screw-down-strap',True)
 save(motor_strap(0,True),'motor-side-retainer',True)
 save(battery_strap(),'battery-screw-down-strap',True)
 for i,x in enumerate(MOTOR_X):
  s=motor_strap(x,clip=(i==0))
  if i==0:
   other=s.rotate((x,d.MY,0),(x,d.MY,1),180)
   cq.exporters.export(other,str(F/'motor-clip-mirror-assembly.stl'))
  print('motor strap/chassis',i,p.intersect(s).val().Volume(),flush=True)
  cq.exporters.export(s,str(F/f'motor-strap-{i}-assembly.stl'))
 for i,x in enumerate(BAT_X):
  s=battery_strap(x)
  print('battery strap/chassis',i,p.intersect(s).val().Volume(),flush=True)
  cq.exporters.export(s,str(F/f'battery-strap-{i}-assembly.stl'))
