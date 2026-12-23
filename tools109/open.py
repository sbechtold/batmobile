import sys
sys.path.insert(0,'tools107')
from build import *
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient
def prism(p,h,z=0):
 return md.CrossSection([np.array(orient(p).exterior.coords[:-1])]).extrude(h).translate((0,0,z))
# central perimeter only. Never extend under the ends or the body bosses
edge=[(-50.9,23.4),(-48.5,30.8),(-46,33.94),(-33,32.94),(-22,29.94),(-10,28.94),(-4,27.94),(1,27.94),(4,25.36),(25.2,25),(25.2,29.96),(29,30.94),(41,33.94),(45.9,32.94),(45.9,25)]
areas=[Polygon([(p[0][0],22.3)]+p+[(p[-1][0],22.3)]) for p in [edge[:9],edge[10:]]]
if __name__=='__main__':
 s=M(t.load(O/'V108-shell.stl'));c=M(t.load(O/'V107-chassis.stl'))
 b=s;d=c
 for p in areas:
  b-=pair(prism(p,4.52,-1))
  d+=pair(prism(p.buffer(-.28,join_style=2),3.5))
 print('cc removed, added',(s.volume()-b.volume())/1000,(d.volume()-c.volume())/1000,flush=True)
 save(d,'V109-chassis')
 save(b,'V109-shell')
