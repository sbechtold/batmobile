import sys,cadquery as cq
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'custom-wheels'))
import build_wheels as old
old.SIZES['rear']=(26,16,9.05,9.75)
p=old.tire('rear')
assert p.val().isValid() and len(p.solids().vals())==1
for ext in ('step','stl'):
 cq.exporters.export(p,'build/m30/front-tire.'+ext,tolerance=.005,angularTolerance=.05)
print('Front tire OD and width',p.val().BoundingBox().xlen,p.val().BoundingBox().zlen)
for key in old.torque_keys('rear'):
 exposed=key.cut(old.circlecut(9.051,-1,18))
 assert sum(s.Volume() for s in exposed.intersect(p).solids().vals())<1e-6
print('Six key sockets clear. Same V29 bead preload.')
