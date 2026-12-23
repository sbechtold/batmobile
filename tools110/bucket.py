import sys
sys.path.insert(0,'tools107')
from build import *
X=[-43.24,-11.24]
def bucket():
 # road frame, open down. Roof flat at Z28
 b=box(-55.95,4.95,-15.2,15.2,9,28)
 # Outer front roof bevel under the sloping hood
 clip=md.Manifold.hull_points([(x,y,z) for x in [-57,-53] for z in [21,29] for y in [10.95+2.1*(x+56)+.85*(28-z),40]])
 b-=pair(clip)
 b-=box(-54.45,3.45,-13.55,13.55,7,26.1)
 b-=box(-57,-54.4,-16,16,7,13.5)
 b-=box(3.35,6,-11.55,11.55,7,19.6)
 b-=pair(box(-32.6,-21.88,13.2,16,7,16))
 for x in X:
  b-=pair(box(x-3.8,x+3.8,13.35,16,7,17))
  lug=box(x-3.6,x+3.6,14,17.1,17,28)+cyl(x,17.1,17,11,3.4)
  b+=pair(lug)
  b-=pair(cyl(x,17.1,16,13,1.16)+cyl(x,17.1,20,9,2.4))
 # Open U slots, tangent circular crowns
 notch=box(-5.8,1.8,12,17,7,20.5)+md.Manifold.cylinder(6,3.8,quality=96).rotate((-90,0,0)).translate((-2,12,20.5))
 b-=pair(notch)
 return b
if __name__=='__main__':
 b=bucket()
 save(b.rotate((180,0,0)).translate((25.5,0,28)),'V110-battery-bucket')
