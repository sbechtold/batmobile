"""Replacement flat-top caps for conversion E. Use the E source data and V174 release ZIP."""
from pathlib import Path
import hashlib
e=Path(__file__).resolve().parent.parent/'captive'/'build.py'
assert hashlib.sha256(e.read_bytes()).hexdigest()=='8631182833d15c86caf5d42b0a18d2d84e5c169ba153be6f252fb6677c1c62aa'
src=e.read_text()
exec(src.split('for n,k,r in')[0])
old=caps.copy()
for i,side in enumerate([-1,1]):
 cap=old[i] if side==1 else mir(old[i])
 # Grow each ear with a 0.25 mm overlap at its seat, staying clear of the cover.
 for x,y in [(6.85,12.27),(-6.85,12.27) if i==0 else (-4.55,10.98)]:
  if x==-4.55:
   block=(zrod(x,y,3.75,6.5,3.05)+box(-4.55,-1.50,10.98,12.3,3.75,6.5))^box(-6.48,0,7.9,15,3,7)
   recess=zrod(x,y,4,7,2.13)
  else:
   block=zrod(6.85,y,3.75,6.5,3.05)+box(4.4,6.85,9.22,15.32,3.75,6.5)
   if x<0:block=block.mirror((1,0,0))
   recess=zrod(x,y,4,7,2.13)
  cap=(cap+block)-recess-zrod(x,y,3.7,4.01,1.16)
 cap-=rod(12.90,16,5.06)+rod(11.90,18,4.50)
 caps[i]=cap if side==1 else mir(cap)
 assert (old[i]-caps[i]).volume()<1e-6
 check(caps[i]-old[i],box(-11,11,-20,20,-1,3.75),'seat unchanged')
 save(['Cap-Straight-F','Cap-Offset-F'][i],caps[i],(180,0,0))
 w=tm.load(out/(['Cap-Straight-F','Cap-Offset-F'][i]+'.stl'))
 face=w.submesh([w.triangles[:,:,2].max(1)<.0001],append=True)
 print('Bed contact mm2',round(face.area,2),'connected sections',len(face.split(only_watertight=False)))
 assert len(face.split(only_watertight=False))==1
 for b in bolts:
  x,y,z,X,Y,Z=b.bounding_box()
  check(zrod((x+X)/2,(y+Y)/2,4,10,2.11),caps[i],'head access')
 # Bound the enlarged roof in narrow bands using the actual exterior outline.
 delta=(caps[i]-old[i]).project()
 gap=100
 for a in np.arange(7.9,15.4,.1):
  band=delta ^ m.CrossSection.square((22,.1)).translate((-11,a if side==1 else -a-.1))
  if band.is_empty():continue
  x,y,X,Y=band.bounds()
  t=clip(clip(clip(clip(p,1,y,1),1,Y,-1),0,x,1),0,X,-1)
  if len(t):gap=min(gap,t[:,:,2].min()-6.5)
 print('New ear roof clearance bound',gap)
 assert gap>.30
# Replay the assembly checks for both new caps.
src=e.read_text()
exec(src[src.index('fixed=dict'):src.index("for n in ['Chassis-E'")])
