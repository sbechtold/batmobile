from build import *
p=cq.importers.importStep(str(F/'batmobile-front-drive-chassis-v6.step'))
q=p.intersect(box(-54,0,2.8,88,58,40)).clean()
save(q,'front-drive-test-chassis-v6')
