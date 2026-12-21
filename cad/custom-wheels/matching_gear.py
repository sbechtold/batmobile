"""Re-export the existing V4 18-tooth prototype axle gear with only the cross-bore changed."""
from build_wheels import *
import sys
sys.path.insert(0,str(P.parent/'rev5'))
import build_drive as d
d.CROSS_D=BORE_D;d.CROSS_W=BORE_W
_,g=d.gears()
g=g.rotate((0,0,0),(1,0,0),90)
bb=g.val().BoundingBox()
g=g.translate((-(bb.xmin+bb.xmax)/2,-(bb.ymin+bb.ymax)/2,-bb.zmin))
save(g,'front-axle-bevel-gear-bore-b')
