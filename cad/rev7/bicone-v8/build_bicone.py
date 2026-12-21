from pathlib import Path
import sys, math
import cadquery as cq
import numpy as np
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent))
import build as b
sys.path.insert(0,str(P.parent))
from check import meshcheck,raster,overlap
d=b.d;m=b.m
# Teeth have a continuous peak ring, slope on both sides, no separate thin tooth flange.
# Active bevel retains pitch cone. Back taper is elongated to self-support during printing.
N=d.NBG;MOD=d.BMOD
FACE=2.10;BELT=0.0;ACTIVE_SCALE=(MOD*math.sqrt(N*N+d.NBP*d.NBP)/2-FACE)/(MOD*math.sqrt(N*N+d.NBP*d.NBP)/2)-.025
A=FACE*math.cos(math.atan(N/d.NBP))
BACK=2.7;BACK_SCALE=.70
Y_PEAK=d.IY+MOD*d.NBP/2
def local(diam=4.5,arm=1.65,back=BACK,scale=BACK_SCALE,belt=BELT):
 pts=d.tooth_profile(N,MOD,.10)
 # local Z=0 lies on the printer bed; broad back face expands to peak at z=BACK.
 # Active face then narrows toward top. Every tooth remains axially continuous.
 sections=[(0,scale),(back,1.)]
 if belt>0:sections.append((back+belt,1.))
 sections.append((back+belt+A,ACTIVE_SCALE))
 wp=cq.Workplane('XY');prev=0
 for z,s in sections:
  if z:wp=wp.workplane(offset=z-prev)
  wp=wp.polyline([(x*s,y*s) for x,y in pts]).close()
  prev=z
 g=wp.loft(combine=True,ruled=True)
 length=sections[-1][0]
 hole=cq.Workplane('XY').workplane(offset=-.1).rect(diam,arm).extrude(length+.2).union(cq.Workplane('XY').workplane(offset=-.1).rect(arm,diam).extrude(length+.2))
 return g.cut(hole).clean()
def world(p):
 # Reverse axial direction from print orientation, peak ring at previous mating datum.
 return p.rotate((0,0,0),(1,0,0),90).translate((m.XF,Y_PEAK+BACK+BELT,10))
def save(name,diam,arm):
 p=local(diam,arm);assert p.val().isValid() and len(p.solids().vals())==1
 cq.exporters.export(p,str(P/(name+'.stl')),tolerance=.006,angularTolerance=.06)
 a=world(p);cq.exporters.export(a,str(P/(name+'-assembly.stl')),tolerance=.006,angularTolerance=.06)
 cq.exporters.export(a,str(P/(name+'.step')))
 meshcheck(P/(name+'.stl'))
 print(name,'bounds',p.val().BoundingBox().xlen,p.val().BoundingBox().ylen,p.val().BoundingBox().zlen,'volume',p.val().Volume(),flush=True)
 return a
if __name__=='__main__':
 a=save('front-axle-bicone-gear-v8-tight',4.50,1.65)
 for label,dd,ww in [('extra-tight',4.35,1.50),('medium',4.65,1.80)]:save('front-axle-bicone-gear-v8-'+label,dd,ww)
 ch=cq.importers.importStep(str(b.F/'batmobile-front-drive-chassis-v6.step'))
 cover=cq.importers.importStep(str(P.parent/'cover-v7/front-drive-one-piece-cover-v7-flat.step'))
 g1=cq.importers.importStep(str(P.parent.parent/'rev5/out/front-drive-compound-gear-test.step'))
 for name,g in [('chassis',ch),('cover',cover)]:
  for off in [0,-.15,-.30]:
   # sweep circular envelope of gear, including widest ring. rotation-independent clearance.
   env=d.cyly(Y_PEAK-A+off-.02,m.XF,10,12.0,A+BACK+.04)
   # actual gear at four rotations, conservative envelope diagnostic
   vals=[round(a.rotate((m.XF,d.IY,10),(m.XF,d.IY+1,10),angle).translate((0,off,0)).intersect(g).val().Volume(),5) for angle in [0,5,10,15]]
   print(name,'offset',off,'gear intersections',vals,'cyl sweep',round(env.intersect(g).val().Volume(),5),flush=True)
 s=raster(b.F/'batmobile-drive-clearance-body-v6-assembly.stl')
 q=raster(P/'front-axle-bicone-gear-v8-tight-assembly.stl');overlap('shell / gear',s,q)
 axis=(m.XF,d.IY,10)
 for off in [0,-.15,-.3]:
  vals=[]
  for angle in [0,9,18,27]:
   g=g1.rotate(axis,(axis[0]+1,axis[1],axis[2]),angle)
   q=a.rotate(axis,(axis[0],axis[1]+1,axis[2]),-angle*d.NBP/d.NBG).translate((0,off,0))
   vals.append(round(g.intersect(q).val().Volume(),5))
  print('mesh axial offset',off,'intersection mm3',vals,flush=True)
 print('max back taper angle from vertical',math.degrees(math.atan((1-BACK_SCALE)*6/BACK)),flush=True)
