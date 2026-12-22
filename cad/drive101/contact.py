"""Find the first mesh intersection as phase is taken up, measured from the inward stop."""
exec(open('cad/drive101/mesh.py').read().split('dz=0')[0])
dz=0
dx=.125
for sign in (-1,1):
 xs=[]
 for i in range(104):
  angle=i*360/(7*104)
  lo,hi=0,6
  for j in range(12):
   mid=(lo+hi)/2
   if overlaps(angle,0,sign*mid): hi=mid
   else: lo=mid
  assert overlaps(angle,0,sign*hi)
  xs.append(c.GetContactsOutput().GetPoint(0)[0]-dx)
 n=sum(x<3.94 for x in xs)
 print(sign,'first contacts inside new toe segment',n,'of 104, range',min(xs),max(xs),flush=True)
 assert n>0 and min(xs)>=3.349
from math import sqrt
gap=3.35-4/sqrt(3)
print('Toe to rotating 4 AF hex at inward stop',gap,'with extra 0.20 displacement',gap-.20)
assert gap-.20>.8
