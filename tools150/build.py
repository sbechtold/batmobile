from records import *
import trimesh as t,shapely as sh,hashlib,struct
from scipy.spatial import Delaunay,cKDTree
from scipy.interpolate import CubicSpline
import vtk
src=Path('out/V148-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='813d9276064993e5b962873165fa026ebd0487d434980b889096c907a306d235'
def step(t):
 t=np.clip(t,0,1)
 return t**3*(10+t*(-15+6*t))
def dist(x,y):
 u=-14.9855+.0042*y*y-x+11.02
 v=y-22.3498+.0033*np.maximum(0,x-8)**2+11.02
 d=np.hypot(np.maximum(u,0),np.maximum(v,0))+np.minimum(0,np.maximum(u,v))-11.02
 return np.maximum(d,x-26.43)+np.maximum(1.2-abs(d-x+26.43),0)**2/4.8
# Preserve both outside limits of the original openings and the end curves.
W=(21.372-1.628-15*.55)/16
R=W/2
Y=np.linspace(1.628+R,21.372-R,16)
def original_slot(y):
 rear=-16.57+.006*y*y+4.3*(y/21)**6
 length=3.64+1.17*(y/21)**2
 return rear-length/2,(length-.64)/2
def slot(y):
 t=1.96+(y-Y[0])*19.08/(Y[-1]-Y[0])
 c,h=original_slot(t)
 return c,h+.332-R
def mask(x,y,z):
 c,h=original_slot(np.minimum(y,21.04))
 low=np.minimum(c-h-1.33,-21.14+.0126*y*y+np.maximum(y-17.73,0)*.72)
 return (x>np.maximum(low,-21.6))&(x<c+h+1.68)&(dist(x,y)>.53)&(y>.87)&(y<22.12)&(z>25.6)&(z<32)
def boundary():
 raw=records(src)
 p=pts(raw)
 x,y,z=p.transpose(2,0,1)
 pick=mask(x,abs(y),z).all(1)
 out=[]
 for side in [1,-1]:
  part=p[pick&(side*y[:,0]>0)].copy()
  part[:,:,1]*=side
  v,f=np.unique(part.reshape(-1,3),axis=0,return_inverse=True)
  f=f.reshape(-1,3)
  e=f[:,[[0,1],[1,2],[2,0]]].reshape(-1,2)
  _,ix,c=np.unique(np.sort(e,axis=1),axis=0,return_index=True,return_counts=True)
  e=e[ix[c==1]]
  print('faces',len(f),'boundary',len(e),'unique',len(np.unique(e)))
  d=dict(e);loops=[]
  while d:
   loop=[next(iter(d))]
   while loop[-1] in d:loop.append(d.pop(loop[-1]))
   loops.append(v[loop[:-1]])
  edge=max(loops,key=len)
  print('loops',len(loops),len(edge),edge.min(0),edge.max(0),sh.is_valid_reason(sh.Polygon(edge[:,:2])))
  out.append(edge)
 print('sym',np.array_equal(np.unique(out[0],axis=0),np.unique(out[1],axis=0)))
 return raw,pick,out
r=vtk.vtkSTLReader();r.SetFileName(str(src));r.Update()
a=vtk.vtkStaticCellLocator();a.SetDataSet(r.GetOutput());a.BuildLocator()
def old(x,y):
 pts=vtk.vtkPoints();a.IntersectWithLine([x,y,60],[x,y,0],.000001,pts,vtk.vtkIdList(),vtk.vtkGenericCell())
 return max(pts.GetPoint(i)[2] for i in range(pts.GetNumberOfPoints()))
def radius_at(x,y):
 k=Y[np.clip(np.rint((y-Y[0])/(Y[1]-Y[0])).astype(int),0,len(Y)-1)]
 c,h=slot(k)
 return np.hypot(np.maximum(abs(x-c)-h,0),y-k)
def baseheight(x,y):
 orig=np.array([old(i,j) for i,j in zip(x,y)])
 def step(t):
  t=np.clip(t,0,1)
  return t*t*(3-2*t)
 floor=31.12-.01145*y*y+.000006*y**4+.35*step((x+18)/5)
 base=CubicSpline([-22,-14,-9,-4,1,9,16,22,26,32,42],[27.4,27.4,28.38,29.58,30.2,30.58,31.7,33.38,34.75,36,35])(x)
 floor=floor*(1-step((x+14)/13))+base*step((x+14)/13)
 # Continue the cowl around the outboard windshield corners over the cavity.
 floor+=1.32*step((x+15.6)/8.7)*step((3-x)/9.6)*step((y-7)/10.9)*step((23.45-y)/3.52)
 v=x+19.79-.0126*y*y
 d=np.hypot(np.minimum(abs(v),abs(v-1.91)),np.maximum(abs(y-9.42)-7.18,0))
 return orig+(floor-orig)*step((1.16-d)/.33)
def apron(x,y):
 return baseheight(x,y)-.94*step((R-radius_at(x,y))/.137)
def grid(edge):
 poly=sh.Polygon(edge[:,:2]);sh.prepare(poly)
 x,y=np.meshgrid(np.arange(-22,-6,.13),np.arange(.82,22.2,.115))
 keep=radius_at(x,y)>.49
 curves=[]
 for k in Y:
  c,h=slot(k)
  curves.append(np.c_[np.linspace(c-h,c+h,21),np.full(21,k)])
  for r in R+np.array([-.159,-.136,-.110,-.086,-.067,-.048,-.023,0,.037,.086]):
   angle=np.linspace(-np.pi/2,np.pi/2,11)
   u=np.r_[h+r*np.cos(angle),np.linspace(h,-h,21)[1:-1]]
   v=np.r_[r*np.sin(angle),np.full(19,r)]
   curves.append(np.c_[c+np.r_[u,-u],k+np.r_[v,-v]])
 xy=np.vstack([np.c_[x[keep],y[keep]],*curves])
 xy=xy[sh.contains_xy(poly,*xy.T)]
 xy=xy[cKDTree(edge[:,:2]).query(xy)[0]>.045]
 # Recover the boundary without introducing any splits on the preserved mesh.
 E=np.arange(len(edge))
 pairs=np.sort(np.c_[E,np.roll(E,1)],1)
 for _ in range(12):
  P=np.vstack([edge[:,:2],xy])
  tri=Delaunay(P).simplices
  ee=np.sort(tri[:,[[0,1],[1,2],[2,0]]].reshape(-1,2),axis=1)
  missing=pairs[~np.isin(pairs[:,0]*len(P)+pairs[:,1],ee[:,0]*len(P)+ee[:,1])]
  if not len(missing):break
  b,c=P[missing].transpose(1,0,2)
  center=(b+c)/2;radius=np.linalg.norm(b-c,axis=1)*.501
  kill=np.unique(np.concatenate(cKDTree(xy).query_ball_point(center,radius))).astype(int)
  if not len(kill):break
  xy=np.delete(xy,kill,axis=0)
 print("Boundary edges requiring local retriangulation",len(missing))
 if len(missing):
  from shapely.ops import split
  lut={tuple(p):i for i,p in enumerate(P)}
  for i,j in missing:
   line=sh.LineString(P[[i,j]])
   touch=sh.crosses(line,sh.polygons(P[tri]))
   region=sh.union_all(sh.polygons(P[tri[touch]]))
   pieces=split(region,line)
   assert len(pieces.geoms)==2
   new=[[lut[tuple(q)] for q in list(sh.orient_polygons(s).exterior.coords)[:3]] for part in pieces.geoms for s in sh.constrained_delaunay_triangles(part).geoms]
   tri=np.vstack([tri[~touch],new])
 tri=tri[sh.contains_xy(poly,*P[tri].mean(1).T)]
 assert len(tri)==2*len(xy)+len(edge)-2
 v=np.vstack([edge,np.c_[xy,apron(*xy.T)]])
 return v,tri
if __name__=='__main__':
 raw,pick,out=boundary()
 assert np.array_equal(np.unique(out[0],axis=0),np.unique(out[1],axis=0))
 v,f=grid(out[0])
 seg=t.Trimesh(np.vstack([v,v*[1,-1,1]]),np.vstack([f,f[:,[0,2,1]]+len(v)]),process=False)
 print(len(seg.faces),'new faces, min area',seg.area_faces.min())
 out=bytes(80)+struct.pack('<I',len(raw)-pick.sum()+len(seg.faces))+raw[~pick].tobytes()+seg.export(file_type='stl')[84:]
 Path('out/V150-shell.stl').write_bytes(out)
 print(hashlib.sha256(out).hexdigest())
