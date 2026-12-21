"""Revision 3 mechanical generation. Units mm. Run with CadQuery 2.x.
Customize dimensions below after measuring actual components.
"""
from pathlib import Path
import cadquery as cq
import json
P=Path(__file__).resolve().parent; F=P/'final'; W=P/'work'
F.mkdir(exist_ok=True);W.mkdir(exist_ok=True)
XF=-72.12;XR=66.88;ZF=10.;ZR=15.125
WHEELBASE=139.;FRONT_OD=20.;REAR_OD=30.25
FRONT_WIDTH=12.;REAR_WIDTH=16.;FRONT_TRACK=64.;REAR_TRACK=78.
FRONT_AXLE_LENGTH=76.;REAR_AXLE_LENGTH=94.
GROUND=3.;THICK=3.5;SEAM=GROUND+THICK
BORE=5.2;SCREW_D=2.3;HEAD_D=4.3;HEAD_DEPTH=2.1
INSERT_D=3.2;INSERT_LENGTH=3.;BOSS_D=7.6
MOUNTS=[(-95,-23),(-95,23),(91,-23),(91,23)]
MOTOR_LENGTH=32.;MOTOR_WIDTH=22.;MOTOR_HEIGHT=20.
TRAY_L=40.;TRAY_W=32.;TRAY_T=2.5;TRAY_X=30.
BATTERY_L=46.;BATTERY_W=34.;BATTERY_H=15.
def box(x,y,z,dx,dy,dz):
 return cq.Workplane('XY').box(dx,dy,dz,centered=(True,True,False)).translate((x,y,z))
def cyl(x,y,z,d,h):
 return cq.Workplane('XY').workplane(offset=z).center(x,y).circle(d/2).extrude(h)
def bore_y(x,y,z,d,length):
 return cq.Workplane('XZ').center(x,z).circle(d/2).extrude(length/2,both=True).translate((0,y,0))
def hole(part,x,y,base=GROUND,thick=THICK):
 return part.cut(cyl(x,y,base-.1,SCREW_D,thick+.2)).cut(cyl(x,y,base-.1,HEAD_D,HEAD_DEPTH+.1))
def slot(part,x,y,z,l,w,h):
 return part.cut(box(x,y,z,l,w,h))
def save(p,name):
 assert p.val().isValid(),name
 assert len(p.solids().vals())==1,name
 cq.exporters.export(p,str(F/(name+'.step')))
 cq.exporters.export(p,str(W/(name+'-assembly.stl')),tolerance=.06,angularTolerance=.12)
 z=p.val().BoundingBox().zmin
 cq.exporters.export(p.translate((0,0,-z)),str(F/(name+'.stl')),tolerance=.06,angularTolerance=.12)
 return dict(name=name,volume=p.val().Volume(),valid=True,bounds=[p.val().BoundingBox().xmin,p.val().BoundingBox().xmax,p.val().BoundingBox().ymin,p.val().BoundingBox().ymax,p.val().BoundingBox().zmin,p.val().BoundingBox().zmax])
def chassis():
 # Widths near wheels are controlled by provisional wheel tracks and widths.
 fw=FRONT_TRACK/2-FRONT_WIDTH/2-1.5;rw=REAR_TRACK/2-REAR_WIDTH/2-1.5
 a=[(-110,20),(-104,27),(-96,31),(-87,30),(-84,fw),(-60,fw),(-56,30),(-43,29),(-20,26),(0,27),(20,30),(36,37),(48,37),(50,rw),(84,rw),(85,33),(95,33),(99,26),(100,20)]
 outline=a+[(x,-y) for x,y in a[::-1]]
 p=cq.Workplane('XY').workplane(offset=GROUND).polyline(outline).close().extrude(THICK)
 # four bearing blocks; round axle bores with robust 3.9mm overhead ligament
 for x,z,track,width in [(XF,ZF,FRONT_TRACK,FRONT_WIDTH),(XR,ZR,REAR_TRACK,REAR_WIDTH)]:
  yy=11. if x<0 else 15.
  for y in [-yy,yy]:
   p=p.union(box(x,y,SEAM-.7,12,8,z-SEAM+6.2))
   # Broad foot and front/rear braces, no obstruction to axle.
   p=p.union(box(x,y,SEAM-.7,18,10,2.0))
   p=p.cut(bore_y(x,y,z,BORE,12))
 # Gear well for rear axle: gear OD <=22 mm, 12 mm wide max.
 p=slot(p,XR,0,GROUND-.1,25,14,THICK+.2)
 # two motor tray attachment points with bottom-facing flush screws.
 for x in (TRAY_X-15,TRAY_X+15):
  for y in (-12,12):
   p=hole(p,x,y)
 # cable / battery strap openings, battery rests on flat protected deck
 for x in (-42,-4):
  for y in (-19,19):p=slot(p,x,y,GROUND-.1,6,2.8,THICK+.2)
 for x,y in MOUNTS:p=hole(p,x,y)
 return p.clean()
def tray():
 p=box(TRAY_X,0,SEAM+.0,TRAY_L,TRAY_W,TRAY_T)
 for y in (-MOTOR_WIDTH/2-1.2,MOTOR_WIDTH/2+1.2):
  p=p.union(box(TRAY_X,y,SEAM+TRAY_T-.1,MOTOR_LENGTH+2,2.2,3.1))
 # 4 bolts with captive nuts, accessible through tray top.
 for x in (TRAY_X-15,TRAY_X+15):
  for y in (-12,12):
   p=p.cut(cyl(x,y,SEAM-.1,2.3,TRAY_T+.2))
   p=p.cut(cq.Workplane('XY').workplane(offset=SEAM+TRAY_T-1.5).center(x,y).polygon(6,4.6).extrude(1.6))
 for x in (TRAY_X-7,TRAY_X+7):
  for y in (-8,8):p=slot(p,x,y,SEAM-.1,3,6,TRAY_T+.2)
 return p.clean()
def axle_test():
 p=box(0,0,0,44,10,3.5)
 for x,d in [(-15,5.),(0,5.2),(15,5.4)]:
  p=p.union(box(x,0,3.0,12,8,12))
  p=p.cut(bore_y(x,0,9,d,12))
 return p.clean()
def screw_test():
 p=box(0,0,0,28,16,3.5)
 for x in (-8,8):p=hole(p,x,0,0)
 return p.clean()
def insert_test():
 p=box(0,0,0,32,12,2)
 for x,d in [(-10,3.),(0,3.2),(10,3.4)]:
  p=p.union(cyl(x,0,1.8,7.6,7.2))
  p=p.cut(cyl(x,0,9-3.25,d,3.35)).cut(cyl(x,0,9-5.35,2.3,5.45))
 return p.clean()
if __name__=='__main__':
 parts=[(chassis(),'batmobile-v3-chassis'),(tray(),'batmobile-v3-motor-mount'),(axle_test(),'batmobile-v3-axle-fit-test'),(screw_test(),'batmobile-v3-screw-fit-test'),(insert_test(),'batmobile-v3-insert-fit-test')]
 print([save(p,n) for p,n in parts],flush=True)
 A=cq.Assembly(name='Rev3 mechanical')
 for p,n in parts[:2]:A.add(p,name=n)
 A.save(str(F/'batmobile-v3-mechanical-assembly.step'))
 (W/'mechanical-report.json').write_text(json.dumps([save(p,n) for p,n in parts],indent=2))
