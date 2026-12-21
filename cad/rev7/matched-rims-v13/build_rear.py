from pathlib import Path
import sys
import cadquery as cq
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent.parent/'custom-wheels'))
import build_wheels as w
w.OUT=P
p=w.rim('rear','keyed',4.75,1.85)
w.save(p,'batmobile-rear-petg-rim-cross-snug')
old=cq.importers.importStep(str(P.parent.parent/'custom-wheels/out/batmobile-rear-petg-rim.step'))
keep=w.circlecut(3.2,-.1,16.2)
diff=abs(old.cut(keep).val().Volume()-p.cut(keep).val().Volume())
print('outside hub volume delta',diff,flush=True);assert diff<.02
# Compare the real STEP bore section against the existing front geometry.
front=cq.importers.importStep(str(P.parent/'front-snug-v12/batmobile-front-petg-rim-cross-snug.step'))
for name,r,h in [('front',front,12),('rear',p,16)]:
 section=w.circlecut(3.,h/2-.05,.1).cut(r)
 expected=w.cross(4.75,1.85,h/2-.05,.1)
 print(name,'bore cross section area',section.val().Volume()/.1,'expected',expected.val().Volume()/.1,flush=True)
 assert abs(section.val().Volume()-expected.val().Volume())<1e-6
