from pathlib import Path
import sys,math
import cadquery as cq
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'drop-in-v9'))
import build_dropin as prev
b=prev.b;m=b.m;prev.P=P
old=cq.importers.importStep(str(P.parent/'sliver-v11/batmobile-front-drive-chassis-v9-no-sliver.step'))
# Recess traced at shell z6.65. X rearwards positive. Keep fender lobes and follow
# the central lower turbine tongue; stop side channels well before axle structure.
# The seam cuts are inset about .6mm; channels terminate in a rounded-ish blend.
half=[(-103.5,0),(-103.4,1.4),(-102.8,2.6),(-101.2,3.3),(-97.0,4.1),(-94.9,5.0),(-94.6,8.5),(-93.9,10.0),(-91.5,11.3),(-89.8,12.5),(-89.2,14.0),(-90.0,15.4),(-92.5,16.1),(-96.0,16.8),(-100.0,17.6),(-104.5,16.9),(-110.0,15.9),(-117.8,14.9),(-125.0,14.9)]
# Match 35 degree chassis perimeter draft via loft. Use x-shift plus smooth side
# displacement; normal offset on tight concave tips could self-intersect.
top=6.35;bottom=2.8
def path(pts):
 return [(x,-y) for x,y in pts[::-1][:-1]]+pts
# Offset along longitudinal axis 2.49mm, flare mouth .9mm. The central tongue is
# not widened, and maximum side relief stays outside the screw keep-out.
bottomhalf=[(x+math.tan(math.radians(35))*(top-bottom), y+(0.9*min(y/12,1))) for x,y in half]
# Front closure extends well beyond existing part. Build cutter from lower loft to deck,
# then extend upper wire vertically to ensure removal of all existing nose lip.
bot=path(bottomhalf);up=path(half)
cut=cq.Workplane('XY').workplane(offset=bottom).polyline(bot).close().workplane(offset=top-bottom).polyline(up).close().loft(ruled=True)
cut=cut.union(cq.Workplane('XY').workplane(offset=top-.001).polyline(up).close().extrude(2.0)).clean()
assert cut.val().isValid()
p=old.cut(cut).clean()
assert p.val().isValid() and len(p.solids().vals())==1
removed=old.intersect(cut);bb=removed.val().BoundingBox()
print('removed volume',old.val().Volume()-p.val().Volume(),'bounds',bb.xmin,bb.xmax,bb.ymin,bb.ymax,bb.zmin,bb.zmax,flush=True)
assert bb.xmax < -85 and bb.zmax<6.55
# preserve all 4 body counterbores and solid ring with radial 1.6 mm margin.
for x,y in m.MOUNTS:
 keep=b.cyl(x,y,2.9,7.5,3.7)
 inter=cut.intersect(keep).val().Volume()
 print('mount keepout',x,y,inter,flush=True);assert inter<1e-6
# no geometry beyond cut, no shape additions, mechanical gear and support zones untouched.
print('gear cradle/axle, other perimeter and all mounting columns unchanged (cut limited to nose)',flush=True)
prev.save(p,'batmobile-front-drive-chassis-v10-contoured-nose')
# Small trial nose piece includes both original front screw holes; crop 36mm from front.
t=p.intersect(b.box(-105,0,2.8,44,90,4)).clean()
prev.save(t,'front-nose-fit-test-v10')
