import sys
sys.path.insert(0,'tools113')
from wires import *
old=part('V123-chassis')
# Extend both sides of each boss by 7.5 mm. Overlap posts and boss by 0.1.
webs=pair(box(-39.84,-32.14,15,20.95,3.5,10.6)+box(-22.34,-14.64,15,20.95,3.5,10.6))
pilots=pair(cyl(-43.24,18.9,7.4,5,.82)+cyl(-11.24,18.9,7.4,5,.82))
plugs=pair(box(-44.24,-42.24,17.9,19.9,7,12)+box(-12.24,-10.24,17.9,19.9,7,12))
save(((old+webs+plugs)-pilots).simplify(1e-6),'V124-chassis')
new=part('V124-chassis')
added=new-old
print('Added mm^3',round(added.volume(),3))
print("Removed from post bores mm^3",round((old-new).volume(),3))
assert abs(((old-new)-pilots).volume())<.001
assert abs((added-webs).volume())<.001
assert abs((webs-new).volume())<.001
assert sum(q.volume()>200 for q in added.decompose())==4  # four inner gaps plus narrow outer ledges
def clear(a,b):assert abs((a^b).volume())<.0001
c=new.translate((0,0,5))
h=part('V123-hatch').translate((0,0,5))
b=part('V113-box').translate((-28.25,0,-27.9)).rotate((180,0,0))
clear(c,b)
clear(c,box(-53.75,-2.75,-13,13,-22,25.5))
for dz in [0,.05,1,2,3,4]:clear(c,h.translate((0,0,-dz)))
for s in [-1,1]:
 y=s*17.85
 clear(c,cyl(-27.24,y,8.51,3,1.62)+cyl(-27.24,y,7.1,6,1)+cyl(-27.24,y,5.1,2,2))
 clear(c,cyl(-27.24,y,-35,40,4))
 for x in X:
  probe=cyl(x,s*18.9,12.41,5,.81)
  clear(c,probe)
for m in wires().values():clear(c,m)
print('Pass box, battery sweep, hatch drop, screws, insert pilots, driver, box post bores, wire routes',flush=True)
clear(webs,part('V116-shell'))
print('Pass added webs vs shell')
p=O/'V124-chassis.stl'
print(hashlib.sha256(p.read_bytes()).hexdigest(),p)
Path('tools124/V124-chassis.stl.xz').write_bytes(lzma.compress(p.read_bytes()))
