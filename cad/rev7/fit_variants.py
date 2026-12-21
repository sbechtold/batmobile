from build import *
import build as b
# alternate sizes only if the provisional P bore does not fit.
for name,D,W in [('extra-tight',4.35,1.50),('medium',4.65,1.80)]:
 b.CROSS_D=D;b.CROSS_W=W
 save(collar(),'rear-axle-retaining-collar-v6-'+name)
 save(driven(D,W),'front-axle-bevel-gear-v6-'+name,((1,0,0),90))
