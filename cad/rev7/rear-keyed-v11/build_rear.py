from pathlib import Path
import sys
import cadquery as cq
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent.parent/'custom-wheels'))
import build_wheels as w
w.OUT=P
for name,d,a in [('front-match',4.95,2.05),('tight',4.50,1.65),('medium',4.65,1.80)]:
 p=w.rim('rear','keyed',d,a)
 w.save(p,'batmobile-rear-petg-rim-cross-'+name)
 print('bore',name,d,a,'volume',p.val().Volume(),flush=True)
 # Compare with original round rim outside central hub.
 old=cq.importers.importStep(str(P.parent.parent/'custom-wheels/out/batmobile-rear-petg-rim.step'))
 outside=w.circlecut(3.2,-.1,16.2)
 diff=abs(old.cut(outside).val().Volume()-p.cut(outside).val().Volume())
 print('outside-hub volume delta',diff,flush=True)
 assert diff<.02
