from patch import *
from skin import shape
m=t.load(src);mask,ids=boundary(m);v,f=np.array(m.vertices),np.array(m.faces)
# Resolve the near-vertical glass and intake walls more densely than the roof.
def stations(coords,steps):
 return np.r_[np.concatenate([np.linspace(a,b,int(np.ceil((b-a)/s)),endpoint=False) for a,b,s in zip(coords,coords[1:],steps)]),coords[-1]]
X=stations([-21.7,-15,-6,15,25,30,37,41.61],[.117,.126,.38,.18,.062,.158,.37])
Y=stations([0,2,15.6,18.8,22.7,23.32],[.108,.192,.108,.058,.133])
x,y=np.meshgrid(X,Y,indexing='ij')
# Sample nested contours along the seal so triangles follow both rounded corners.
import contourpy
from scipy.spatial import Delaunay,cKDTree
d=shape(x,y,True)
cg=contourpy.contour_generator(x=x,y=y,z=d)
strips=[]
for level in [-.69,-.53,-.41,-.31,-.21,-.11,-.025,.046,.122,.20,.28,.355,.43,.50,.59,.73]:
 for pts in cg.lines(level):
  line=sh.LineString(pts)
  strips.append(sh.get_coordinates(sh.line_interpolate_point(line,np.arange(0,line.length-.032,.087))))
extra=np.vstack(strips)
# Replace grid samples in the seal band, retaining the original rectangle.
core=np.c_[x.ravel(),y.ravel()]
sel=(abs(d.ravel())>.74)&(cKDTree(extra).query(core)[0]>.05)
xy=np.vstack([core[sel],extra])
x,y=xy.T
xx,z=shape(x,y)
positive=np.c_[xx,y,z]
neg=y>0
mirror=np.where(neg,len(x)+np.cumsum(neg)-1,np.arange(len(x)))
tri=Delaunay(xy).simplices
tri=np.vstack([tri,mirror[tri[:,[0,2,1]]]])+len(v)
grid=np.vstack([positive,positive[neg]*[1,-1,1]])
idx=np.where((x==X[0])|(x==X[-1])|(y==Y[-1]))[0]
edges=np.r_[idx,mirror[idx[neg[idx]]]]
edges=edges[np.argsort(np.arctan2(grid[edges,1],grid[edges,0]-10))]+len(v)
v=np.vstack([v,grid])
poly=sh.Polygon(v[ids,:2],[v[edges,:2]])
assert poly.is_valid,sh.is_valid_reason(poly)
mapping={tuple(v[i,:2]):i for i in np.r_[edges,ids]}
# Constrain short spokes through the transition band to prevent long slivers.
from scipy.spatial import cKDTree
from shapely.ops import polygonize
tree=cKDTree(v[edges,:2])
spokes=[]
for i in ids:
 j=edges[tree.query(v[i,:2])[1]]
 line=sh.LineString(v[[i,j],:2])
 if poly.covers(line) and not any(line.crosses(old) for old in spokes[-8:]):
  spokes.append(line)
cells=[c for c in polygonize(sh.unary_union([poly.boundary,*spokes])) if poly.contains(c.representative_point())]
assert abs(sum(c.area for c in cells)-poly.area)<1e-5
ring=np.array([[mapping[tuple(pt)] for pt in list(sh.orient_polygons(p).exterior.coords)[:3]] for c in cells for p in sh.constrained_delaunay_triangles(c).geoms])
new=np.vstack([tri,ring])
piece=t.Trimesh(v,new,process=False)
print('patch',len(new),'min area',piece.area_faces.min(),flush=True)
raw=src.read_bytes()[84:]
a=np.frombuffer(raw,dtype='u1').reshape(-1,50)
assert np.array_equal(a[:,12:48].copy().view('<f4').reshape(-1,3,3),v[f])
import struct
out=bytes(80)+struct.pack('<I',len(a)-mask.sum()+len(new))+a[~mask].tobytes()+piece.export(file_type='stl')[84:]
Path('out/V147-shell.stl').write_bytes(out)
print('sha',hashlib.sha256(out).hexdigest())
