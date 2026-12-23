import sys
sys.path.insert(0,'tools113')
from parts import *
x=-27.24
def tab(d=0):
 # Offsets keep the 0.30 clearance through the root and tip radii.
 w=5.2+d; y=22+d
 a=box(x-w,x+w,13.1,20,0,3.5)+box(x-3.2,x+3.2,19.5,y,0,3.5)
 for sign in [-1,1]:
  a+=cyl(x+sign*3.2,20,0,3.5,2+d)
  m=x+sign*7
  a+=box(min(x+sign*w,m),max(x+sign*w,m),13.2+d,15,0,3.5)-cyl(m,15,-1,6,1.8-d)
 return pair(a)
h=(box(-53.95,-2.55,-13.2,13.2,0,3.5)+tab())-pair(clearance(x,17.85))
c=(part('V113-chassis')-tab(.3)).simplify(.000001)
if __name__=='__main__':
 save(h,'V123-hatch')
 save(c,'V123-chassis')
