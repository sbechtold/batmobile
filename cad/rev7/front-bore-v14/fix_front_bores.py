from pathlib import Path
import sys
import cadquery as cq
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'drop-in-v9'))
import build_dropin as prev
m=prev.m;prev.P=P
D=5.50
# Identical center and axial extent to the original front bearing bore, just +0.30mm diameter.
cut=m.bore_y(m.XF,-11,m.ZF,D,12).union(m.bore_y(m.XF,11,m.ZF,D,12))
for filename,name in [(P.parent/'nose-v12/batmobile-front-drive-chassis-v10-contoured-nose.step','batmobile-front-drive-chassis-v14-front-bore-5p5'),(P.parent/'sliver-v11/front-drive-test-chassis-v9-no-sliver.step','front-drive-test-chassis-v14-front-bore-5p5')]:
 old=cq.importers.importStep(str(filename))
 p=old.cut(cut).clean()
 assert p.val().isValid() and len(p.solids().vals())==1
 delta=old.val().Volume()-p.val().Volume()
 print(name,'removed mm3',delta,flush=True);assert 0<delta<100
 for y in [-11,11]:
  newhole=m.bore_y(m.XF,y,m.ZF,D,12)
  print('front bore',y,D,'intersection mm3',p.intersect(newhole).val().Volume(),flush=True)
  assert p.intersect(newhole).val().Volume()<1e-5
 rem=old.intersect(cut)
 bb=rem.val().BoundingBox()
 print('trim bounds',bb.xmin,bb.xmax,bb.ymin,bb.ymax,bb.zmin,bb.zmax,flush=True)
 assert bb.xmax<-69.3 and bb.xmin>-75
 assert abs(delta-rem.val().Volume())<.01
 print('all material changes limited to front bearing bores; rear bearings unchanged',flush=True)
 prev.save(p,name)
