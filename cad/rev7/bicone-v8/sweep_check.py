from build_bicone import *
# Exact radial envelope of all tooth positions, including asymmetric tapers.
env=cq.Workplane('XZ').polyline([(0,0),(6*BACK_SCALE,0),(6,BACK),(6*ACTIVE_SCALE,BACK+A),(0,BACK+A)]).close().revolve(360,(0,0),(0,1))
env=world(env)
ch=cq.importers.importStep(str(b.F/'batmobile-front-drive-chassis-v6.step'))
cv=cq.importers.importStep(str(P.parent/'cover-v7/front-drive-one-piece-cover-v7-flat.step'))
for off in [0,-.15,-.30]:
 for n,p in [('chassis',ch),('cover',cv)]:print(n,off,'rotational envelope overlap mm3',env.translate((0,off,0)).intersect(p).val().Volume(),flush=True)
