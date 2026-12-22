from pathlib import Path
import sys
sys.path.insert(0,'tools107')
from build import *
# Station: x, half width, vertical wall height, roof half width, roof height.
stations=[
 (-85,18,9,6,13),(-82,19,14,9,23),(-77,19,16,10,26),(-56,19,16,10,26),
 (-51,28,17,21.30,24.07),(-46,34,14,21.30,24.07),(-33,33,15,21.30,24.07),
 (-22,30,15,21.30,24.07),(-10,29,16,21.30,24.07),(-4,28,16,11,30),
 (6,28,20,12,35),(17,28,22,12,38),(29,31,21,13,39),
 (41,34,16,13,38),(46,33,16,11,36),(51,25.5,20,10,34),
 (57,26,19,9,32),(66,26,17,8,28),(75,26,15,8,24),(81,25,13,8,22)]
def pts(row):
 x,w,h,r,z=row
 h=min(h,z-1.04*(w-r))
 h=max(4.0,h)
 return [(x,d*y,k) for d in [-1,1] for y,k in [(w,3.5),(w,h),(r,z)]]
def cut():
 pieces=[md.Manifold.hull_points(pts(a)+pts(b)) for a,b in zip(stations,stations[1:])]
 k=md.Manifold.batch_boolean(pieces,md.OpType.Add)
 # Keep the paired central bosses and their full attachment roots
 k-=pair((box(16.9,25.1,17.45,36,3,18)+box(16.9,25.1,30,36,29,30.55)).hull())
 return k
if __name__=='__main__':
 a=t.load(O/'V107-shell.stl');s=M(a);k=cut()
 b=s-k
 print('removed cc',(s.volume()-b.volume())/1000,'areas',s.surface_area(),b.surface_area(),flush=True)
 save(b,'V108-shell')
