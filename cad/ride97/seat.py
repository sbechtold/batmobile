from chassis import *
plate=read(D/'chassis-bed.step').translate((0,0,5))
for x,y,floor in [(52.135,4.8,7.5),(66.88,1.64,7.8)]:
 assert plate.isInside((x,y,floor-.001)) and not plate.isInside((x,y,floor+.001))
 assert abs(plate.intersect(pin(x,y,4,.5,5)).Volume()-3.141592653589793*.25*(floor-5))<1e-5
 print('Floor X',x,'remaining',floor-5,'mm')
for x in (-95,91):
 for y in (-23,23):
  assert plate.intersect(pin(x,y,5,2.14,2.1)).Volume()<1e-6
  assert plate.intersect(pin(x,y,5,1.14,3.5)).Volume()<1e-6
  assert plate.isInside((x+1.8,y,7.11))
for y in [-7.5,7.5]:
 assert plate.intersect(pin(-61,y,5,.82,3.5)).Volume()<1e-6
for x,z,cy,_,L in s['stations']:
 for side in [-1,1]:
  for dx in [-4.1,4.1]:
   assert plate.isInside((x+dx,side*cy,z-5.01))
   assert not plate.isInside((x+dx,side*cy,z-4.99))
print('All body counterbores seat at 7.10, heads Z5.10. Both switch pilots open. Eight cap pilots 5 deep for 4 engagement.')
print('Nominal spur to pocket floor',15.125-6.733-7.5,'18T to pocket floor',15.125-6.32-7.8)
