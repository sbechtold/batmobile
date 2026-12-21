from pathlib import Path
import sys
import cadquery as cq
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'drop-in-v9'))
import build_dropin as prev
b=prev.b;d=b.d;r=b.r;m=b.m
prev.P=P
def hit(a,b):return a.intersect(b).val().Volume()
def read(p):return cq.importers.importStep(str(p))
old=read(P.parent/'drop-in-v9/batmobile-front-drive-chassis-v7-drop-in.step')
cover=read(P.parent/'cover-v7/front-drive-one-piece-cover-v7-flat.step')
# trim rear inner heel of negative-Y front axle block, full height above deck.
# No change to central/outboard bore, bearing opposite side, or compound bearing posts.
heel=b.box(-67.9,-7.8,6.35,4.0,3.8,9.0)
# Also clear the small protrusion directly alongside the bevel pinion at floor edge.
p=old.cut(heel).clean()
print('heel removed mm3',old.val().Volume()-p.val().Volume(),flush=True)
# Subtract exact original cantilever profile outside the replacement cylinders.
# Keep intentional motor saddle and battery tray structures.
base=d.chassis()
def legacy_stem(x,y,center):
 sign=1 if y>center else -1
 y0=center+sign*(13.2 if center else 14.0)
 mid=13.0 if center else 10.6
 hi=14.2 if center else 13.2
 pts=[(y0-.9,6.4),(y0+.9,6.4),(y0+.9,mid),(y+3.5,hi),(y-3.5,hi),(y0-.9,mid)]
 return cq.Workplane('YZ').workplane(offset=x-3.5).polyline(pts).close().extrude(7)
posts=[]
for xs,ys,top,center in [(r.MOTOR_X,[d.MY-r.MOFF,d.MY+r.MOFF],r.MPAD,d.MY),(r.BAT_X,[-r.BOFF,r.BOFF],r.BPAD,0)]:
 for x in xs:
  for y in ys:
   stem=legacy_stem(x,y,center)
   col=b.cyl(x,y,6.30,8.0,top-6.30+.1)
   excess=stem.cut(col).cut(base)
   pre=p.val().Volume();p=p.cut(excess).clean()
   print('legacy lip',x,y,'removed mm3',round(pre-p.val().Volume(),5),flush=True)
   posts.append((x,y,top,col))
# Preserve full cylinder walls & bores relative to previous geometry.
for x,y,top,col in posts:
 v0=hit(old,col);v1=hit(p,col)
 print('column unchanged',x,y,round(v0-v1,7),flush=True);assert abs(v0-v1)<1e-4
# A shallow flat edge relief, limited to motor side. 0.55 mm maximum trim.
# preserves full 4 mm screw-head contact, remaining cover remains exactly 3 mm thick.
origcover=cover
cover=cover.cut(b.box(-48.9,1.1,11.9,2.2,10.2,3.2)).clean()
# clearance into chassis at flange for thickness up to 2mm and .25mm axial movement;
# extra .25 axial and radial margin to rotating flange.
flange_relief=d.cylx(-50.0,d.MY,d.MZ,14.75,2.85)
p=p.cut(flange_relief).clean()
print('cover trim volume',origcover.val().Volume()-cover.val().Volume(),flush=True)
for x in b.KX:
 for y in b.KY:
  head=b.cyl(x,y,12,4.,3).cut(b.cyl(x,y,11.9,2.3,3.2))
  ratio=hit(cover,head)/hit(origcover,head)
  print('cover head annulus retained',x,y,ratio,flush=True);assert ratio>.9999
# Actual flange: 14.25 OD, starts 2.5mm from motor face; axial thickness not measured.
# Test as nominal 0.7 and more conservative 1.5mm, with up to 0.25mm forward movement.
for t,shift in [(.7,0),(1.0,0),(1.5,0),(1.5,.25),(2.,0),(2.,.25)]:
 flange=d.cylx(d.MFACE-2.5-t-shift,d.MY,d.MZ,14.25,t)
 print('flange thickness',t,'forward shift',shift,'cover collision',round(hit(cover,flange),6),'chassis collision',round(hit(p,flange),6),'local axial margin',round(d.MFACE-2.5-t-shift+50.0,3),flush=True)
 # 2mm is a sensitivity case, not required to clear.
 if t<=2.:assert hit(cover,flange)<1e-5 and hit(p,flange)<1e-5
# Model actual gear-side hub envelope from flange to tooth start, max diameter equal to flange
hub=d.cylx(d.MFACE-9.5,d.MY,d.MZ,7.0,7.0)
pin=d.cylx(d.MFACE-15.5,d.MY,d.MZ,14.5,6)
g=read(P.parent.parent/'rev5/out/front-drive-compound-gear-test.step')
bevel=read(P.parent/'bicone-v8/front-axle-bicone-gear-v8-tight.step')
for name,part in [('hub assumed 7mm',hub),('motor pinion',pin),('compound gear',g),('bicone',bevel),('cover',cover)]:
 print('chassis',name,'overlap',round(hit(p,part),7),flush=True)
 assert hit(p,part)<1e-5
# Axle ring remaining outside trimmed inner heel, 5.3 mm long of full original bore.
ring=d.cyly(-15,m.XF,10,11.5,5.3).cut(d.cyly(-15.1,m.XF,10,5.2,5.5))
print('axle full-ring preserved fraction',hit(p,ring)/hit(old,ring),flush=True);assert abs(hit(p,ring)-hit(old,ring))<1e-4
for x in b.KX:
 for y in b.KY:
  ring=b.cyl(x,y,10.2,3.4,1.7).cut(b.cyl(x,y,10.1,1.65,1.9))
  print('cover screw wall fraction',x,y,hit(p,ring)/hit(old,ring),flush=True)
  # cover screw boss outermost wall may get shallow flange scallop, pilot and inner wall must be intact.
  inner=b.cyl(x,y,8.1,4.0,3.9).cut(b.cyl(x,y,8.0,1.65,4.2))
  print('core boss wall fraction',hit(p,inner)/hit(old,inner),flush=True);assert abs(hit(p,inner)-hit(old,inner))<1e-4
assert hit(p,prev.sweep())<1e-5
print('drop-in envelope overlap',hit(p,prev.sweep()),flush=True)
for z in [0,1,2,3,4,6,10,15]:
 v=hit(p,g.translate((0,0,z)));print('gear lift',z,'overlap',v,flush=True);assert v<1e-5
print('total material removed',old.val().Volume()-p.val().Volume(),flush=True)
prev.save(cover,'front-drive-one-piece-cover-v8-flange-relief')
prev.save(p,'batmobile-front-drive-chassis-v8-clean')
prev.save(p.intersect(b.box(-54,0,2.8,88,58,40)).clean(),'front-drive-test-chassis-v8-clean')
# export diagnostic components in assembly coords; not intended for printing
for n,a in [('motor-flange-visual',d.cylx(d.MFACE-4.5-.25,d.MY,d.MZ,14.25,2.0)),('motor-hub-visual',hub),('motor-can-visual',d.cylx(d.MFACE,d.MY,d.MZ,24,33.5)),('motor-pinion-visual',pin)]:
 cq.exporters.export(a,str(P/(n+'.stl')),tolerance=.01,angularTolerance=.06)
