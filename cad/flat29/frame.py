"""Replacement perimeter for V28, same recess and suspension datums."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'flush28'))
import build as base
import cadquery as cq
base.D=Path('build/m29')
# Upper skirt at z8.45. Wheel openings are cut through the entire skirt.
half=[(-103.7,1.5),(-102,3.45),(-98,4.4),(-95,5.4),(-92.2,10.6),(-90.7,13),(-91.5,14.65),(-95,15.75),(-101,16.65),(-108,15.7),(-114,14.8),(-117,14.85),(-117,23),(-116.2,25.35),(-114.5,28.05),(-112,30.9),(-109,33.1),(-106,34.6),(-103,35.6),(-99,36.35),(-94,37.1),(-88,37.6),(-56,37.85),(-49,37.8),(-46,37.2),(-43,35),(-40,33.8),(-35,33.1),(-28,32.05),(-20,31.1),(-12,30.2),(-5,29.92),(0,30.05),(6,30.7),(12,31.95),(17,33.4),(22,35.25),(26,37.2),(30,40.35),(33,41.7),(38,42.85),(44,43.95),(50,44.4),(84,44.45),(92,43.95),(98,43.15),(101,42.1),(103,40.7),(104.5,38.85),(105.35,35.8),(105.45,27.4),(104.75,24.7),(102,22.2),(101.6,12)]
def layer(inset):
 pts=[]
 for i,(x,y) in enumerate(half):
  dx=0;dy=-1
  if i<5:dx=1;dy=-.55
  elif i<=11:dy=.6;dx=1 if i>=10 else .05
  elif x<-103:dx=1;dy=-.75
  elif x>101:dx=-1;dy=-.4
  pts.append((x+dx*inset,y+dy*inset))
 return pts+[(x,-y) for x,y in pts[::-1]]
# A 1.15 mm setback on each long side over 5.45 mm of rise.
def shape(a,z,h,gap=0):
 if a is base.outer and z==3:
  return (cq.Workplane().workplane(offset=z).polyline(layer(1.15)).close()
   .workplane(offset=h).polyline(layer(0)).close().loft(ruled=True))
 return original(a,z,h,gap)
original=base.outline
base.outline=shape
base.tools()
