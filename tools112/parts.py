import sys
sys.path.insert(0,'tools107')
from build import *
X=[-43.24,-11.24]
def part(name):return M(t.load(O/(name+'.stl')))
def bucket():
 b=part('V111-battery-bucket').translate((-25.5,0,-28)).rotate((180,0,0))
 # remove forward wall and rear end. keep side walls clear of hood slope.
 b-=box(-57,-54.1,-16,16,7,29)
 b-=box(-4.2,8,-17,17,7,29)
 b+=box(-59.25,-53,-10.6,10.6,26.1,28)+box(-59.25,-57.75,-10.6,10.6,11.5,27)
 b+=pair(box(-5.85,-4.2,10.8,15.2,9,27.5))
 return b
def chassis():
 c=part('V109-chassis')
 c+=box(-65,-57.45,-9,9,0,3.5)
 c-=box(-66.3,-59.9,-5.6,5.6,-1,4)
 c-=pair(cyl(-63.1,7.5,-1,5,.82))
 c-=box(-57.75,-53,-13.57,13.57,-1,9)
 return c
def hatch():
 return part('V107-hatch')+box(-57.45,-53,-13.3,13.3,0,3.5)
def offset(n):
 return -3.3 if n=='battery' else -2.1 if n in ['riser','switch-slider','switch-envelope'] else 0
if __name__=='__main__':
 save(bucket().rotate((180,0,0)).translate((31.725,0,28)),'V112-bucket')
 save(chassis(),'V112-chassis')
 save(hatch(),'V112-hatch')
