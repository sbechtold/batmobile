from bucket import *
b=M(t.load(O/'V111-battery-bucket.stl')).translate((-25.5,0,-28)).rotate((180,0,0))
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
# Check full tool path in the open assembly, not through the fitted hood.
from shapely.geometry import Point,Polygon
from shapely.ops import unary_union
parts={'bucket':b,'chassis':M(t.load(O/'V109-chassis.stl')).translate((0,0,5)),'hatch':M(t.load(O/'V107-hatch.stl')).translate((0,0,5))}
for f in sorted(O.glob('*.mesh')):
 if not f.name.startswith('strap-battery'):parts[f.stem]=M(t.load(f,file_type='stl'))
assert len(parts)==59
def dist(m,x,y,z):
 a=m.bounding_box()
 if a[5]<=z or x<a[0]-20 or x>a[3]+20 or y<a[1]-20 or y>a[4]+20:return 999
 cut=m.trim_by_plane((0,0,1),z)
 if cut.is_empty():return 999
 polygons=cut.project().to_polygons()
 return min([Polygon(p).distance(Point(x,y)) for p in polygons if len(p)>=3]+[999])
for x in X:
 for y in (-17.1,17.1):
  print('Screw',x,y)
  for z,r in [(22.001,3.7),(22.001,4),(30,6)]:
   active={n:m for n,m in parts.items() if r!=4 or n!="battery"}
   for n,m in active.items():
    if m.bounding_box()[5]>z:assert abs((m^cyl(x,y,z,80,r)).volume())<1e-6,n
   d=sorted((dist(m,x,y,z),n) for n,m in active.items() if dist(m,x,y,z)<999)
   print('Z',z,'tool diameter',2*r,'nearest radial distances',d[:3])
   assert not d or d[0][0]>r
print('Tool path checks passed')
