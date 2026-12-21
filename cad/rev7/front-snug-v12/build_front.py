from pathlib import Path
import sys
import cadquery as cq
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent.parent/'custom-wheels'))
import build_wheels as w
w.OUT=P
old=cq.importers.importStep(str(P.parent.parent/'custom-wheels/out/batmobile-front-petg-rim.step'))
for name,d,a in [('snug',4.75,1.85),('light-snug',4.85,1.95)]:
 p=w.rim('front','keyed',d,a)
 w.save(p,'batmobile-front-petg-rim-cross-'+name)
 keep=w.circlecut(3.2,-.1,12.2)
 diff=abs(old.cut(keep).val().Volume()-p.cut(keep).val().Volume())
 print('bore',name,d,a,'outside hub volume delta',diff,flush=True)
 assert diff<.02
