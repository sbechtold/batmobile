"""Continuous swept envelopes about nominal axes, exact CAD, in mm."""
from chassis import *
from math import sqrt
plate=read(D/'chassis-bed.step').translate((0,0,5))
cap=read('old/CAD/bearing-cap-x4.step').translate((0,0,-2.6)).rotate((0,0,0),(1,0,0),-90)
cover=aft(s['install'](read('old/CAD/compound-cover-x1.step')))
def clear(a,b,label):
 v=a.intersect(b).Volume()
 assert v<1e-5,(label,v)
def shaft(a,b,x,z,r):return pin(x,a,z,r,b-a,(0,1,0))
for x,z,cy,_,L in s['stations']:
 for side in (-1,1):
  y=side*cy
  item=cap.translate((x,y,z))
  for a,b,r in [(-L/2,-cy-2.8,4/sqrt(3)),(-cy-2.8,-cy+2.8,1.8),(-cy+2.8,cy-2.8,4/sqrt(3)),(cy-2.8,cy+2.8,1.8),(cy+2.8,L/2,4/sqrt(3))]:
   rot=shaft(a,b,x,z,r)
   clear(plate,rot,'axle sweep')
   clear(item,rot,'axle cap')
   clear(plate,box(x,(a+b)/2,z,2*r,b-a,24),'drop')
  for sign in [-1,1]:
   clear(plate,pin(x+sign*4.1,y,z-4,.82,4),'cap pilot')
   clear(item,pin(x+sign*4.1,y,z,1,4),'cap hole')
  print('axle',x,y,'rotation, drop and cap pilots pass')
for obj,label in [(plate,'deck'),(cover,'cover')]:
 for name,a,b,y,r in [('spur',49.21,55.06,4.801609756705,6.733),('journal',43.51,62.93,4.801609756705,1.8)]:
  env=axial(a,y,15.125,r,b-a)
  clear(obj,env,name)
  print(label,name,'distance',obj.distance(env))
 for start,end,r,R in [(3.95,4.65,2.40,2.99),(4.65,5.4,2.99,4.05)]:
  for dx in [0,.125,.25]:
   cone=aft(cq.Solid.makeCone(r,R,end-start,(-72.12+start+dx,s['Y'],13),(1,0,0)))
   clear(obj,cone,'bevel')
   if label=='deck':
    for dz in range(1,9):clear(obj,cone.translate((0,0,dz)),'bevel insertion')
 for dy in [-.2,0,.2]:
  for a,b,r,R in [(2.10,3.16,4.28,6.32),(3.16,5.7,6.32,4.1)]:
   clear(obj,aft(cq.Solid.makeCone(r,R,b-a,(-72.12,s['Y']+a+dy,13),(0,1,0))),'18T')
  clear(obj,shaft(-5.6984+dy,-.89839+dy,66.88,15.125,4.36),'hub')
 for a,b,r in [(49.26,55.26,7.25),(42.01,44.51,7.125),(42.26,49.26,3.5)]:
  env=axial(a,-3,24.125,r,b-a)
  clear(obj,env,'motor')
  print(label,'motor envelope',r,obj.distance(env))
print('gear, hub and motor sweeps pass')
