"""Axle G only. Use conversion E's prepared trial/data and V174 ZIP working directory."""
from pathlib import Path
import hashlib
e=Path(__file__).resolve().parent.parent/'captive'/'build.py'
assert hashlib.sha256(e.read_bytes()).hexdigest()=='8631182833d15c86caf5d42b0a18d2d84e5c169ba153be6f252fb6677c1c62aa'
exec(e.read_text().split('for n,k,r in')[0])
out=P
before=rotor
rotor=gear.translate((0,.425,0))+ax+pair(stop)
window=box(-8,8,-5.71,2.89,-8,8)
assert abs(((rotor-window)-(before-window)).volume())<1e-7
assert abs(((before-window)-(rotor-window)).volume())<1e-7
name='Rear-Axle-G-14T-0.425mm'
save(name,rotor,(90,0,0))
file=out/(name+'.stl')
w=tm.load(file)
assert w.is_volume and w.is_watertight and w.body_count==1 and abs(w.extents[2]-86)<1e-5
print('Watertight solid, shaft unchanged beyond hub. SHA256',hashlib.sha256(file.read_bytes()).hexdigest())
# F ear extensions are outside the central gear sweep. Check a conservative envelope.
for side in [-1,1]:
 print('Shell envelope clearance',side,min(distance(p,0,6.4,side,down)-6.31 for down in [True,False]))
assert (rod(-5.41,3.01,6.31)^ (base+caps[0]+caps[1]+get('cover'))).volume()<1e-6
d=get('V102-compound-7T').translate((0,-4.80161,0))
driven=rotor^box(-7,7,-6,12,-7,7)
for shift in [0,-.125,.125]:
 check(rotor.translate((0,shift,0)),pair(br).translate((0,.4*shift,0)),'bearing')
 gaps=[]
 for angle in np.arange(0,360/7,.5):
  compound=d.rotate((angle,0,0)).translate((0,4.80161,0))
  bevel=driven.rotate((0,-angle/2,0)).translate((0,shift,0))
  gap=compound.min_gap(bevel,.5)
  assert gap>0,(shift,angle)
  gaps.append(gap)
  if int(angle*2)%4==0:
   for sign in (-1,1):
    assert (bevel.rotate((0,sign*4,0))^compound).volume()>1e-7
 print('Axial shift, poses, min/max unloaded spacing mm',shift,len(gaps),round(min(gaps),5),round(max(gaps),5))
print('At 26 phases per position a forced 4-degree axle turn with pinion held reaches interference in both directions. No load or strength test.')
