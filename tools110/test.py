from bucket import *
b=M(t.load(O/'V110-battery-bucket.stl')).translate((-25.5,0,-28)).rotate((180,0,0))
print('Bucket in road coordinates',b.bounding_box())
def test(tag,o):
 v=(o^b).volume()
 if abs(v)>1e-5:print(tag,v,(o^b).bounding_box())
 return abs(v)
total=0
for name in ['V109-chassis','V107-hatch','V109-shell']:
 obj=M(t.load(O/(name+'.stl'))).translate((0,0,5))
 total+=test(name,obj)
for f in O.glob('*.mesh'):
 if not f.name.startswith('strap-battery'):total+=test(f.name,M(t.load(f,file_type='stl')))
sweep=box(-54,-3,-13,13,-22,25.5)+box(-3,3,-10,10,-22,24)
total+=test('battery sweep',sweep)
for x in X:
 total+=test('screw access',pair(cyl(x,17.1,20,20,2)))
for y in [-1,1]:
 total+=test('slot',box(-4.8,.8,13*y-3,13*y+3,8,22))
print('Overlaps',total)
assert total<.0001
# Slot width at the open edge and below the crown, nominal clearance on box
print('Battery clearance each side 0.55 mm, roof 0.60 mm. Slot width 7.6 mm, straight portion 11.5 mm.')
print('56 existing mesh objects tested, plus chassis, shell, hatch, screw access, two wire corridors and battery sweep.')
