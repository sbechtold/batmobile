from wires import *
b=part('V112-bucket').translate((-31.725,0,-28)).rotate((180,0,0))
c=part('V112-chassis').translate((0,0,5));h=part('V112-hatch').translate((0,0,5))
s=part('V109-shell').translate((0,0,5))
items={f.stem:M(t.load(f,file_type='stl')).translate((offset(f.stem),0,0)) for f in sorted(O.glob('*.mesh')) if not f.name.startswith('strap-battery')}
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
check('travel',box(-57.3,-6.3,-13,13,-22,25.5)+box(-6.3,-.3,-10,10,-22,24),fixed|{n:m for n,m in items.items() if n!='battery'})
for n,m in hardware().items():check(n,m,fixed|items|{'hatch':h})
used={}
for n,m in wires().items():
 check(n,m,fixed|items|used|{'hatch':h})
 used[n]=m
for x in X:
 for y in [-17.1,17.1]:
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
