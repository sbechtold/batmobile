from pathlib import Path
import sys, math, json
import cadquery as cq
import numpy as np
from scipy.ndimage import gaussian_filter1d
P=Path(__file__).resolve().parent; F=P/'out'
sys.path.insert(0,str(P.parent/'rev6'));import revise as r
d=r.d;m=d.m
sys.path.insert(0,str(P.parent/'rev4'));import voxel_shell as v
shell=np.load(v.W/'shell-front-drive-relief.npz')['shell']
# Default bore P; adjustable after printing gauge.
CROSS_D=4.50; CROSS_W=1.65
SW_TOP=6.5; SW_PILOT=1.65
COL_D=8.0
KX=(-63.3,-52.2); KY=(d.IY-6.0,d.IY+6.0); KTOP=12.
def box(*a):return d.box(*a)
def cyl(*a):return d.cyl(*a)
def save(p,n,orient=None): 
 assert p.val().isValid() and len(p.solids().vals())==1,n
 cq.exporters.export(p,str(F/(n+'-assembly.stl')),tolerance=.022,angularTolerance=.08)
 cq.exporters.export(p,str(F/(n+'.step')))
 if orient:p=p.rotate((0,0,0),orient[0],orient[1])
 b=p.val().BoundingBox()
 p=p.translate((-(b.xmin+b.xmax)/2,-(b.ymin+b.ymax)/2,-b.zmin))
 cq.exporters.export(p,str(F/(n+'.stl')),tolerance=.022,angularTolerance=.08)
 print(n, 'valid',p.val().Volume(),flush=True)
def profile():
 # Sample actual lower shell silhouette, ignore isolated tiny lobes; smooth in x.
 k=np.argmin(abs(v.Z-6.65)); a=shell[k]
 xs=np.arange(-116.7,106,3.0)
 upper=[]
 for x in xs:
  ij=np.argmin(abs(v.X-x)); q=np.abs(v.Y[a[:,ij]])
  upper.append(float(q.max()) if len(q) else 0)
 upper=np.array(upper)
 # interpolate gaps in open arches rather than copying disconnected voxel outlines
 valid=upper>12
 upper=np.interp(xs,xs[valid],upper[valid])
 upper=gaussian_filter1d(upper,.65)-.40
 # tyre exclusion envelope at deck height, maintain at least 1.0 mm lateral clearance.
 for cx,cz,rad,inside in [(m.XF,m.ZF,10,26),(m.XR,m.ZR,15.125,31)]:
  dx=math.sqrt(max(0,(rad+1.2)**2-(cz-6.15)**2))
  inside_mask=abs(xs-cx)<dx
  upper[inside_mask]=np.minimum(upper[inside_mask],inside-1.)
 # simple polygon with preserve broad shape; actual shell front/rear taper
 pts=[(float(xx),float(y)) for xx,y in zip(xs,upper)]
 # use regular samples to avoid very short edges in tapered offset
 return pts+[(x,-y) for x,y in pts[::-1]]
def plate():
 pts=profile()
 # positive taper on downward extrusion reduces underside around the whole perimeter.
 return cq.Workplane('XY').workplane(offset=6.35).polyline(pts).close().extrude(-3.35,taper=35)

def columns(p):
 for x in r.MOTOR_X:
  for y in [d.MY-r.MOFF,d.MY+r.MOFF]:
   p=p.union(cyl(x,y,5.8,COL_D,r.MPAD-5.8));p=r.insert(p,x,y,r.MPAD)
 for x in r.BAT_X:
  for y in [-r.BOFF,r.BOFF]:
   p=p.union(cyl(x,y,5.8,COL_D,r.BPAD-5.8));p=r.insert(p,x,y,r.BPAD)
 return p
def chassis():
 p=r.chassis()
 # cut all former insert-post geometry outside motor saddle and battery tray; cylinder union
 # ensures a continuous 8mm solid load path to floor, pilot re-drilled after adding.
 p=columns(p)
 # replace perimeter at floor with shell-derived bevel, preserve all upper hardware
 platep=plate()
 p=p.intersect(box(0,0,6.23,260,110,50)).union(platep)
 # low rear shell nub is preserved; shallow relief on top of floor only
 p=p.cut(box(104,0,5.10,7.5,7.0,1.5))
 # preserve four flush M2 body screw mounts and gear access openings
 for x,y in m.MOUNTS:p=m.hole(p,x,y)
 p=p.cut(box(m.XF,-1.5,2.8,13.8,9.3,3.9))
 p=p.cut(box(d.SPUR_X,d.IY,2.8,7.2,14.4,3.9))
 # restore floor switch platform to 6.5 top (was 9.5), then drill direct-thread blind/through pilots.
 p=p.cut(box(80,0,6.5,24.2,12.2,6.8))
 p=p.union(box(80,0,3.1,23,10,3.4))
 p=p.cut(box(80,0,2.85,11.2,6.4,4))
 for x in [72.5,87.5]:p=p.cut(cyl(x,0,2.9,SW_PILOT,3.8))
 # longer screw pads, no tiny keepers. New 7mm posts/feet merge into floor.
 for x in KX:
  for y in KY:
   p=p.union(cyl(x,y,5.8,6.5,KTOP-5.8))
   p=p.cut(cyl(x,y,8.1,1.65,4.0))
 # ensure lower journal open and gear rotation free, re-cut new column intrusions.
 for x in KX:
  p=p.cut(d.cylx(x-3.5,d.IY,10,4.1,7))
  p=p.cut(box(x,d.IY,10,2.8,4.1,4))
 # trim screw post intrusions into spinning gear swept cylinders (leave pilots untouched if possible)
 p=p.cut(d.cylx(-60.7,d.IY,10,13.9,6.4))
 p=p.cut(d.cylx(-68.55,d.IY,10,7.65,4))
 # motor pinion swept clearance
 p=p.cut(d.cylx(-60.8,3,19,15.4,6.6))
 # tire swept clearance, half-mm margin inside wheel envelope
 for xx,zz,rr,yy in [(m.XF,m.ZF,10.4,25.5),(m.XR,m.ZR,15.525,30.5)]:
  p=p.cut(d.cyly(yy,xx,zz,2*rr,30)).cut(d.cyly(-yy-30,xx,zz,2*rr,30))
 # re-open wheel axle bearings
 for x,z,yy in [(m.XF,10,11),(m.XR,15.125,15)]:
  for y in [-yy,yy]:p=p.cut(m.bore_y(x,y,z,5.2,12))
 # ensure front gear access and switch slot after joining floor
 return p.clean()
def cover():
 # One-piece arch with wide four screw pads and negative-side connecting spine;
 # recess clears spur, pinion, and motor gear, keeping drive side open.
 p=box(-57.75,d.IY-6.0,KTOP,18.1,6.5,6.6)
 for x in KX:
  p=p.union(box(x,d.IY,KTOP,5.5,18.5,3.0))
 # overhead roof extends across compound spur but motor engagement cut removes right section
 p=p.union(box(-57.5,d.IY-2.5,16.6,11.6,12,2.0))
 # swept clearance over compound gear, shaft and spur
 p=p.cut(d.cylx(-61,d.IY,10,14.4,7))
 p=p.cut(d.cylx(-69,d.IY,10,7.9,4.5))
 p=p.cut(d.cylx(-69,d.IY,10,4.1,22))
 # clearance for original motor pinion & flange; open side for mating contact
 p=p.cut(d.cylx(-61,3,19,15.3,7.2))
 # gear on front axle swept envelope with .5 mm margin
 p=p.cut(d.cyly(-5.4,m.XF,10,13.4,7.6))
 for x in KX:
  for y in KY:
   p=p.cut(cyl(x,y,KTOP-.1,2.3,8))
   p=p.cut(cyl(x,y,KTOP+3,4.5,7))
 p=p.cut(box(-70,0,11.9,8,60,12))
 return p.clean()
def driven(diam=CROSS_D,arm=CROSS_W,face=2.10,steep=-.025):
 # retain tooth count/pitch diameter. Extend tapered tooth face toward cone apex
 # and increase small-end radial scale modestly to establish additional contact.
 n=d.NBG; other=d.NBP; mod=d.BMOD
 delta=math.atan(n/other); R=mod*math.sqrt(n*n+other*other)/2
 large=d.tooth_profile(n,mod,.10)
 sc=(R-face)/R+steep # scale relative to old small end, slightly fuller tooth tips
 aw=face*math.cos(delta)
 small=[(x*sc,y*sc) for x,y in large]
 gear=cq.Workplane('XY').polyline(small).close().workplane(offset=aw).polyline(large).close().loft(combine=True,ruled=True)
 large_y=d.IY+mod*d.NBP/2
 gear=d.toy(gear,m.XF,large_y-aw,10)
 gear=gear.union(d.cyly(large_y-aw-.1,m.XF,10,7.8,aw+3))
 cut=cq.Workplane('XZ').center(m.XF,10).rect(diam,arm).extrude(20,both=True).union(cq.Workplane('XZ').center(m.XF,10).rect(arm,diam).extrude(20,both=True))
 return gear.cut(cut).clean()
def collar():
 p=cq.Workplane('XY').circle(3.8).extrude(2.7)
 p=p.faces('>Z or <Z').edges().chamfer(.18)
 a=cq.Workplane('XY').workplane(offset=-.1).rect(CROSS_D,CROSS_W).extrude(2.9).union(cq.Workplane('XY').workplane(offset=-.1).rect(CROSS_W,CROSS_D).extrude(2.9))
 return p.cut(a).clean()
if __name__=='__main__':
 p=chassis();save(p,'batmobile-front-drive-chassis-v6')
 save(cover(),'front-drive-one-piece-cover-v6',((0,1,0),180))
 save(driven(),'front-axle-bevel-gear-v6-tight',((1,0,0),90))
 save(collar(),'rear-axle-retaining-collar-v6-tight')
