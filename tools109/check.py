from open import *
from scipy.spatial import cKDTree
from shapely.geometry import Point
a,b,c,d,h=[t.load(O/(n+'.stl')) for n in ['V108-shell','V109-shell','V107-chassis','V109-chassis','V107-hatch']]
def diff(x,y):
 v=x.vertices[cKDTree(y.vertices).query(x.vertices)[0]>.0001]
 if len(v):
  v=v[t.proximity.closest_point(y,v)[1]>.0001]
  if len(v):
   print('Changed vertex bounds',v.min(0),v.max(0))
   assert np.all((v[:,0]>=-50.91)&(v[:,0]<=45.91)&(abs(v[:,1])>=22.29)&(v[:,2]<=3.53))
for x,y in [(a,b),(b,a),(c,d),(d,c)]:diff(x,y)
for m in [b,d,h]:assert m.is_volume and m.body_count==1
assert np.array_equal(a.bounds,b.bounds)
A,B,C,D,H=map(M,[a,b,c,d,h])
for name,o in [('shell vs chassis',B^D),('shell vs hatch',B^H),('chassis vs hatch',D^H),('shell added',B-A),('chassis removed',C-D)]:
 v=o.volume();print(name,v,flush=True);assert abs(v)<.001
# Compare horizontal sections against outside edge of each side panel
from shapely.geometry import LineString
for z in [.4,1.6,3.3,3.51]:
 rings=B.slice(z).to_polygons()
 segs=[LineString(np.vstack([p,p[0]])) for p in rings]
 widths=[]


 for x in np.arange(-50.8,45.9,.1):
  if 4<=x<=25.2:continue
  ys=[g.intersection(LineString([(x,22),(x,50)])) for g in segs]
  ys=sorted([p.x*0+p.y for q in ys for p in getattr(q,'geoms',[q]) if p.geom_type=='Point' and not p.is_empty])
  if len(ys)>=2:widths.append((ys[1]-ys[0],x))
 print('Sampled rail at',z,'minimum lateral span and x',min(widths))
