import collections, struct, math, subprocess, hashlib, pathlib
name='V104-spring-seat'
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
hole=min(math.hypot(x,y) for x,y,z in v)*2*math.cos(math.pi/144)
clearance=(hole-8/math.sqrt(3))/2
print('Centered radial bore margin over rear hex corners',round(clearance,3))
assert clearance>0.18
gap=15-5.2/2-5.698390243295
floor=min(z for x,y,z in v if abs(math.hypot(x,y)-3.2)<1e-4)
height=max(z for x,y,z in v)
print('V102 centered gap',round(gap,3),'minimum lip separation at inward stop',round(gap-.2-2*height,3))
print('Spring height range',round(gap-.2-2*floor,3),round(gap+.2-2*floor,3))
assert gap-.2>2*height
wire=.5
od=6
free=7
spring_margin=(od-2*wire-8/math.sqrt(3))/2
pocket=min(math.hypot(x,y) for x,y,z in v if z>floor+0.1)*2*math.cos(math.pi/144)
assert spring_margin>0.18 and pocket>od+.35
print('Centered spring radial clearance to shaft',spring_margin,'minimum pocket diameter',pocket)
print('Compression for 7 mm free length',free-gap+2*floor-.2,free-gap+2*floor+.2)
