import collections, struct, math, subprocess, hashlib, pathlib
name='V105-spring-seat'
subprocess.run(['openscad','--export-format','binstl','-o',name+'.stl',name+'.scad'],check=True)
data=pathlib.Path(name+'.stl').read_bytes()
edges=collections.Counter()
v=set()
vol=0
for t in struct.iter_unpack('<12fH',data[84:]):
 a,b,c=t[3:6],t[6:9],t[9:12]
 v.update([a,b,c])
 edges.update([(a,b),(b,c),(c,a)])
 vol+=sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3]) for i in range(3))/6
assert all(n==1 and edges[y,x]==1 for (x,y),n in edges.items())
assert vol>0 and len(v)-len(edges)//2+len(edges)//3==0
print('Closed mesh, triangles',len(edges)//3,'volume mm3',round(vol,3))
print('SHA256',hashlib.sha256(data).hexdigest())
def close(x,y):return abs(x-y)<.0001
def rad(p):return math.hypot(*p[:2])
hexpts=[p for p in v if rad(p)<2.49]
assert len(hexpts)==12
for z in [.2,.5]:
 pts=[p for p in hexpts if close(p[2],z)]
 assert len(pts)==6
 for k in range(6):
  ang=math.pi*(k+.5)/3
  assert close(max(x*math.cos(ang)+y*math.sin(ang) for x,y,_ in pts),2.15)
print('Hex across flats 4.30, centered flat clearance per side',.15)
base=min(z for x,y,z in v)
ring=[rad(p) for p in v if close(p[2],base)]
assert close(base,0) and len(ring)==288
assert all(close(r,2.6) or close(r,3.5) for r in ring)
assert close(min(ring),2.6) and close(max(ring),3.5)
assert close(min(p[2] for p in hexpts),.2)
print('Contact ring ID 5.20 OD 7.00 relief 0.20')
floor=max(p[2] for p in hexpts)-base
height=max(p[2] for p in v)-base
assert close(floor,.5) and close(height,1.4)
assert close(max(map(rad,v)),4.05)
assert close(min(rad(p) for p in v if p[2]>.6),3.2)
gap=15-5.2/2-5.698390243295
for shift in [-.2,0,.2]:
 space=gap+shift-2*floor
 assert close(space,gap+shift-2*.50)
 assert gap+shift-2*height>3.5
 print('Axle shift, spring space, compression at 7 free',shift,round(space,4),round(7-space,4))
print('Centered 5 mm spring ID to axle corner',round(2.5-4/math.sqrt(3),4))
