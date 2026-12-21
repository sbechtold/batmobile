from pathlib import Path
import sys
import cadquery as cq
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'drop-in-v9'))
import build_dropin as prev
b=prev.b;d=b.d;m=b.m;prev.P=P
read=lambda f:cq.importers.importStep(str(f))
old=read(P.parent/'cleanup-v10/batmobile-front-drive-chassis-v8-clean.step')
# same horizontal footprint as V8 heel trim; extend all the way past bearing top (15.5).
# V8 stopped at z=15.35 leaving 0.15mm top skin.
heel=b.box(-67.9,-7.8,6.35,4.0,3.8,13.0)
removed=old.intersect(heel)
print('removed volume mm3',removed.val().Volume(),flush=True)
for s in removed.solids().vals():
 bb=s.BoundingBox();print('removed bounds',bb.xmin,bb.xmax,bb.ymin,bb.ymax,bb.zmin,bb.zmax,flush=True)
p=old.cut(heel).clean()
assert p.val().isValid() and len(p.solids().vals())==1
assert p.intersect(heel).val().Volume()<1e-6
print('remaining trim volume',p.intersect(heel).val().Volume(),flush=True)
# Bearing full-width outer portion remains; verify cover bearing posts and gear insertion.
ring=d.cyly(-15,m.XF,10,11.5,5.3).cut(d.cyly(-15.1,m.XF,10,5.2,5.5))
assert abs(p.intersect(ring).val().Volume()-old.intersect(ring).val().Volume())<1e-5
print('outer axle bearing ring unchanged',flush=True)
delta=old.val().Volume()-p.val().Volume()
print('total volume delta',delta,flush=True)
assert abs(delta-removed.val().Volume())<.005
assert all(s.BoundingBox().zmin>15.3 for s in removed.solids().vals())
print('four cover screw posts unchanged: removed geometry entirely above z15.3; posts terminate at z12',flush=True)
assert p.intersect(prev.sweep()).val().Volume()<1e-5
print('gear drop-in clearance envelope overlap zero',flush=True)
prev.save(p,'batmobile-front-drive-chassis-v9-no-sliver')
prev.save(p.intersect(b.box(-54,0,2.8,88,58,40)).clean(),'front-drive-test-chassis-v9-no-sliver')
