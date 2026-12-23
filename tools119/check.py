import sys
sys.path.insert(0,'tools107')
from build import *
a,b=[M(t.load(O/('V%d-rim-x4.stl'%i))) for i in (118,119)]
print('V118 and V119 volume mm3',a.volume(),b.volume())
for d in [a-b,b-a]:
 print('Delta',d.bounding_box(),d.volume())
 for region in [cyl(0,0,-1,19,2.78),cyl(0,0,-1,10.29,11)]:
  assert abs((d^region).volume())<.00001
 assert abs((d-cyl(0,0,0,18,8.66)).volume())<.00001
print('Socket, screw seat, tire interface unchanged')
