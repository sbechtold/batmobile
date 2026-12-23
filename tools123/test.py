from parts123 import *
from wires import *
b=part('V113-box').translate((-28.25,0,-27.9)).rotate((180,0,0))
c=part('V123-chassis').translate((0,0,5));h=part('V123-hatch').translate((0,0,5))
s=part('V116-shell').translate((0,0,5))
items={f.stem:M(t.load(f,file_type='stl')).translate(((-2.1 if f.stem in ("riser","switch-envelope","switch-slider") else 0),0,0)) for f in sorted(O.glob('*.mesh')) if not f.name.startswith("strap-battery") and f.stem!="battery"}
items["battery"]=box(-53.75,-8.75,-13,13,8.5,25.5)
for n in list(items):
 if n.startswith("M2-bat"):items[n]=items[n].translate((0,1.8*np.sign(items[n].bounding_box()[1]),0))
bad=[]
def check(name,m,others):
 for n,o in others.items():
  if np.any(np.array(m.bounding_box()[3:])<=o.bounding_box()[:3]) or np.any(np.array(o.bounding_box()[3:])<=m.bounding_box()[:3]):continue
  q=m^o;v=q.volume()
  if abs(v)>.0001:print('HIT',name,n,v,np.round(q.bounding_box(),3));bad.append(name)
check('chassis',c,{'shell':s,'hatch':h}|{n:m for n,m in items.items() if not n.startswith('M2-')})
check('bucket',b,items|{'shell':s,'chassis':c,'hatch':h})
fixed={'shell':s,'chassis':c,'bucket':b}
for n in ['riser','switch-envelope','switch-slider','battery']:
 check(n,items[n],fixed|{k:m for k,m in items.items() if k!=n})
check('travel',box(-53.75,-2.75,-13,13,-22,25.5),fixed|{n:m for n,m in items.items() if n!='battery'})
for n,m in hardware().items():check(n,m,fixed|items|{'hatch':h})
used={}
for n,m in wires().items():
 check(n,m,fixed|items|used|{'hatch':h})
 used[n]=m
for x in X:
 for y in [-18.9,18.9]:
  check('driver',cyl(x,y,22.001,70,4)+cyl(x,y,30,60,6),{'bucket':b,'chassis':c}|items|used)
print('Tests, conflicts',len(bad))
assert not bad
for n,m in used.items():
 check(n,m,{k:o for k,o in hardware().items() if k not in {'Yellow':['LugB','TabB'],'Red':['LugA','Snap'],'Black':['TabA','Snap']}[n]})
 print(n,'estimated routed length mm',round(m.volume()/(np.pi*.8**2),1))
assert not bad
print('Bucket / motor axial gap',items['motor-can'].bounding_box()[0]-b.bounding_box()[3])
print('Snap / motor axial gap',items['motor-can'].bounding_box()[0]-hardware()['Snap'].bounding_box()[3])
print('Pass nominal 1.6 mm wire, hardware, rigid sweep, 4 vertical driver paths, shell removed for driver access')
check('full 51mm envelope',box(-53.75,-2.75,-13,13,8.5,25.5),fixed|{'hatch':h})
for y in [17.85,-17.85]:
 screw=cyl(-27.24,y,5.1,2,2)+cyl(-27.24,y,7.1,6,1)
 check('hatch screws',screw,fixed|{'hatch':h})
for z in [9,14,17,21,25]:
 # End wall at X=-1.5 has only one centered opening below its round crown
 for y in [-11,-3,0,3,11]:
  plug=box(-1.6,-1.4,y-.05,y+.05,z-.05,z+.05)
  ratio=(b^plug).volume()/plug.volume()
  assert abs(ratio-(0 if y==0 and z<19 else 1))<.0001
assert not bad
print('Pass full connected 51 x 26 x 17 rectangular envelope, hatch screws and single end slot samples')
for sign in [-1,1]:
 y=sign*17.85
 check('driver from underside',cyl(-27.24,y,-35,40,4),fixed|{'hatch':h})
 check('M2 insert',cyl(-27.24,y,8.51,3,1.62),fixed)
assert not bad
for dz in [.05,1,2,3,4]:
 check('hatch drop',h.translate((0,0,-dz)),fixed)
assert not bad and h.bounding_box()[2]==5 and c.bounding_box()[2]==5
assert abs((c-part('V113-chassis').translate((0,0,5))).volume())<.0001
print('Hatch removal, insert pilot, 8 mm underside tool access, 5 mm ground clearance passed')
for name in ['V113-hatch','V123-hatch']:
 m=t.load(O/(name+'.stl'));sec=m.section([0,0,1],[0,0,1])
 from shapely.geometry import Polygon,Point
 boundary=max([Polygon(p[:,:2]) for p in sec.discrete],key=lambda p:p.area)
 for y in [-17.85,17.85]:
  distance=boundary.exterior.distance(Point(-27.24,y))-2.15
  print(name,y,'minimum recess edge material',round(distance,3))
  if name.startswith('V123'):assert distance>1.99
