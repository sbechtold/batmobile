import sys
sys.path.insert(0,'tools107')
from build import *
X=[-43.24,-11.24]
def part(name):return M(t.load(O/(name+'.stl')))
def bucket():
 b=box(-55.65,-.85,-14.65,14.65,8.5,27.9)
 # external bevel under hood, taper out to the full roof
 clip=md.Manifold.hull_points([(x,y,z) for x in [-60,-54.65,-51] for z in [21,30] for y in [(42.45-z)/1.1+max(0,x+54.65),40]])
 b-=pair(clip)
 b-=box(-54.25,-2.25,-13.5,13.5,7,26.1)
 slot=box(-2.7,-.45,-2.4,2.4,7,17)+md.Manifold.cylinder(3,2.4,quality=96).rotate((0,90,0)).translate((-3,0,17))
 b-=slot
 for x in X:
  b+=pair(box(x-3.45,x+3.45,14.4,20.95,17,20))
  b-=pair(cyl(x,18.9,16,6,1.16))
 return b
def chassis():
 c=part('V112-chassis')
 # clear old towers, fill former hatch and recut
 c-=pair(box(-48,-6,13.45,20.6,3.5,14))
 c+=box(-57.95,3.65,-19.95,19.95,0,3.5)
 c-=box(-54.25,-2.25,-13.5,13.5,-1,5)
 for x in X:
  c+=pair(box(x-3.5,x+3.5,15,21,3.4,12))
  c-=pair(cyl(x,18.9,7.4,5,.82))
 x=-27.24
 c+=pair(box(-47,2,19.4,20.6,3.4,10.6))
 c+=pair(box(x-5,x+5,15,20.95,3.4,10.6))
 c-=pair(box(x-3.9,x+3.9,13.2,20.45,-1,3.5))
 c-=pair(socket(x,17.85))
 return c
def hatch():
 x=-27.24
 h=box(-53.95,-2.55,-13.2,13.2,0,3.5)+pair(box(x-3.6,x+3.6,13,20.15,0,3.5))
 return h-pair(clearance(x,17.85))
if __name__=='__main__':
 save(bucket().rotate((180,0,0)).translate((28.25,0,27.9)),'V113-box')
 save(chassis(),'V113-chassis')
 save(hatch(),'V113-hatch')
