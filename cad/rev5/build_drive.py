from pathlib import Path
import math,sys,json
import cadquery as cq
import numpy as np
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'rev4'))
import mechanical as m
# hardware and coordinates in original assembly datum
XF=m.XF; ZF=10; GROUND=3; SEAM=6.5
MFACE=-45; MY=3.; MZ=19.; MDIAM=24.; MLEN=33.5
MODULE=14.5/(12+2); N1=12; N2=11
C=MODULE*(N1+N2)/2
IY=MY-math.sqrt(C*C-(MZ-ZF)**2)
SPUR_X=MFACE-12.5
APEX_X=XF; APEX_Y=IY
BMOD=.6; NBP=10; NBG=18
ALEN=60; CROSS_D=4.75; CROSS_W=1.80
SWX=80; SWY=0; SWFACE=7.8; SWPLATE=.5; SWSEAT=SWFACE+SWPLATE
F=P/'out';F.mkdir(exist_ok=True)
def box(x,y,z,dx,dy,dz):return m.box(x,y,z,dx,dy,dz)
def cyl(x,y,z,d,h):return m.cyl(x,y,z,d,h)
def cylx(x0,y,z,d,L):
 return cq.Workplane('YZ').workplane(offset=x0).center(y,z).circle(d/2).extrude(L)
def cyly(y0,x,z,d,L):
 # XZ plane normal -Y; extrude negative for +Y
 return cq.Workplane('XZ').workplane(offset=-y0).center(x,z).circle(d/2).extrude(-L)
def save(p,name,bed=True):
 assert p.val().isValid(),name
 assert len(p.solids().vals())==1,(name,len(p.solids().vals()))
 cq.exporters.export(p,str(F/(name+'-assembly.stl')),tolerance=.025,angularTolerance=.08)
 cq.exporters.export(p,str(F/(name+'.step')))
 bb=p.val().BoundingBox()
 cq.exporters.export(p.translate((0,0,-bb.zmin)),str(F/(name+'.stl')),tolerance=.025,angularTolerance=.08)
 print(name,'bounds', [round(x,2) for x in [bb.xmin,bb.xmax,bb.ymin,bb.ymax,bb.zmin,bb.zmax]],flush=True)
# Involute approximations, with reduced tooth thickness for printed backlash.
def tooth_profile(n,mod,backlash=.12,pa=20):
 rp=n*mod/2;rb=rp*math.cos(math.radians(pa));ra=rp+mod;rr=max(.1,rp-1.25*mod)
 def inv(r):
  t=math.sqrt(max(0,(r/rb)**2-1));return t-math.atan(t)
 th=math.pi/(2*n)-backlash/(2*rp)+inv(rp)
 def ang(r):return max(.025,th-inv(r))
 pts=[]
 for k in range(n):
  c=2*math.pi*k/n
  r0=max(rb,rr)
  pts.append((rr*math.cos(c-ang(r0)),rr*math.sin(c-ang(r0))))
  for r in np.linspace(r0,ra,6):
   a=c-ang(r);pts.append((r*math.cos(a),r*math.sin(a)))
  for a in np.linspace(c-ang(ra),c+ang(ra),4)[1:]:
   pts.append((ra*math.cos(a),ra*math.sin(a)))
  for r in np.linspace(ra,r0,6)[1:]:
   a=c+ang(r);pts.append((r*math.cos(a),r*math.sin(a)))
  a=c+ang(r0);pts.append((rr*math.cos(a),rr*math.sin(a)))
  for a in np.linspace(a,c+2*math.pi/n-ang(r0),5)[1:-1]:
   pts.append((rr*math.cos(a),rr*math.sin(a)))
 return pts
def local_spur(n,mod,width):
 return cq.Workplane('XY').polyline(tooth_profile(n,mod)).close().extrude(width)
def bevel(n,other,mod,face):
 # Straight tapered tooth approximation, not a production-generated mating pair.
 delta=math.atan(n/other);R=mod*math.sqrt(n*n+other*other)/2
 b=min(face,R/3);sc=(R-b)/R
 large=tooth_profile(n,mod,.10)
 # scaled small end at z=0; large end at z=b*cos(delta)
 small=[(x*sc,y*sc) for x,y in large]
 wp=cq.Workplane('XY').polyline(small).close().workplane(offset=b*math.cos(delta)).polyline(large).close().loft(combine=True,ruled=True)
 return wp, b*math.cos(delta), delta
def tox(p,x,y,z):return p.rotate((0,0,0),(0,1,0),90).translate((x,y,z))
def toy(p,x,y,z):return p.rotate((0,0,0),(1,0,0),-90).translate((x,y,z))
def gears():
 spur=tox(local_spur(N2,MODULE,5.6),SPUR_X-2.8,IY,ZF)
 pin,ax,delta=bevel(NBP,NBG,BMOD,1.65)
 # large-end plane pitch radius of mate
 p_large=XF+BMOD*NBG/2
 pin=tox(pin,p_large-ax,IY,ZF)
 shaft=cylx(p_large-ax-.15,IY,ZF,3.6,(-49.0)-(p_large-ax-.15))
 compound=spur.union(pin).union(shaft).clean()
 driven,aw,delta=bevel(NBG,NBP,BMOD,1.65)
 large_y=IY+BMOD*NBP/2
 driven=toy(driven,XF,large_y-aw,ZF)
 # solid hub extends rearward past bevel teeth and cross-bore through full length
 hub=cyly(large_y-aw-.1,XF,ZF,7.8,aw+3.0)
 driven=driven.union(hub)
 cross=(cq.Workplane('XZ').center(XF,ZF).rect(CROSS_D,CROSS_W).extrude(20,both=True)
        .union(cq.Workplane('XZ').center(XF,ZF).rect(CROSS_W,CROSS_D).extrude(20,both=True)))
 driven=driven.cut(cross).clean()
 return compound,driven

def chassis():
 p=m.chassis()
 # fill obsolete rear gear well and motor mount recesses, retain original screw holes elsewhere
 p=p.union(box(m.XR,0,3,25,14,3.5))
 for x in (m.TRAY_X-15,m.TRAY_X+15):
  for y in [-12,12]:p=p.union(cyl(x,y,3,m.HEAD_D,3.5))
 # clear inner forward bearing heel for bevel pinion sweep, retain full axle bore
 p=p.cut(box(-67.1,-7.7,6.4,3.3,3.9,7.8))
 # front gear openings in 3.5 mm floor
 p=p.cut(box(XF,-1.5,2.8,13.2,7.4,3.9))
 p=p.cut(box(SPUR_X,IY,2.8,7.2,14.4,3.9))
 # intermediate bearing cradles, open top. 4.0 mm journal slot.
 for x in [-63.3,-52.2]:
  base=box(x,IY,6.4,2.7,9,5.6)
  # slotted journal: lower U semicircle and open above
  base=base.cut(cylx(x-2,IY,10,4.0,4)).cut(box(x,IY,10,3.3,4.0,5))
  p=p.union(base)
  # small side holes for keeper screws (M2 pilot, thread directly or use zip ties)
  for yy in [IY-3.25,IY+3.25]:
   p=p.cut(cyl(x,yy,9.8,1.7,4))
 # Two motor saddles: side retainers with hollow cylindrical cradle and zip-tie slots.
 for x in [-39,-17.5]:
  saddle=box(x,MY,6.4,4.0,27.8,10.5)
  saddle=saddle.cut(cylx(x-2.5,MY,MZ,24.6,5.0))
  p=p.union(saddle)
  for y in [MY-13,MY+13]:p=p.cut(box(x,y,2.9,5.6,2.8,4.0))
 # Battery pocket centered rear of motor; strap channels.
 for y in [-14.2,14.2]:p=p.union(box(22,y,6.4,55,1.6,3.5))
 for x in [-5.8,49.8]:p=p.union(box(x,0,6.4,1.6,27,3.5))
 for x in [6,38]:
  for y in [-17.1,17.1]:p=p.cut(box(x,y,2.9,5.6,2.8,4.0))
 # switch well. Slider below face by 4.5mm -> bottom z=3.3 (above chassis bottom).
 # pocket open downward, roof/top flange at z8.3, reinforced insert columns above.
 p=p.union(box(SWX,SWY,6.4,24,12,6.6))
 p=p.cut(box(SWX,SWY,2.9,20.6,6.6,SWSEAT-2.9))
 p=p.cut(box(SWX,SWY,SWSEAT-.1,11.2,6.4,6))
 for x in [SWX-7.5,SWX+7.5]:
  p=p.cut(cyl(x,SWY,SWSEAT-.1,3.2,3.5))
  p=p.cut(cyl(x,SWY,SWSEAT-.1,2.3,4.7))
 return p.clean()
def keeper():
 # two identical removable U journal keeper plates, seat across open slot
 p=box(0,0,0,2.7,9,1.8)
 for y in [-3.25,3.25]:p=p.cut(cyl(0,y,-.1,2.2,2))
 return p.clean()
if __name__=='__main__':
 p=chassis();g1,g2=gears()
 save(p,'batmobile-front-drive-chassis-v4')
 save(g1,'front-drive-compound-gear-test')
 save(g2,'front-axle-bevel-gear-test')
 save(keeper(),'front-drive-bearing-keeper')
 print('motor',MFACE,MY,MZ,'intermediate y',IY,'estimated reduction',N2/N1*NBG/NBP)
