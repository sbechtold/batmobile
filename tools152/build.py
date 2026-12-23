from records import *
import trimesh as t,hashlib
from scipy.interpolate import CubicSpline as CS
from scipy.spatial import Delaunay,cKDTree
import shapely as sh,struct
src=Path('out/V151-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='3746abdab0ae7f10c1a8e94adb240c9e7ee7b1ab41aeb891af82fd638d77aef3'
def step(u):
 u=np.clip(u,0,1)
 return u*u*(3-2*u)
X=[-112,-111,-110,-109,-108,-107,-106,-105,-104,-103,-102,-101,-100,-99]
T=CS(X,[10.39,11.31,12.17,13.055,13.92,14.747,15.56,16.349,17.127,17.894,18.66,19.421,20.174,20.919])
B=CS(X,[27.87,29.31,30.62,31.94,33.19,34.34,35.36,36.267,37.071,37.799,38.42,38.932,39.36,39.72])
def mask(x,y,z):
 return (x>-111.84)&(x<-100.8)&(y>25.67)&(z>9.24)&(y>B(x)-5.4)&(z>T(x)-4.72)
def proj(x,y,z):
 return np.stack([x,z-y+20],axis=-1)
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
  edge=max(loops,key=len).astype(float)
  print('loops',len(loops),len(edge),edge.min(0),edge.max(0),sh.is_valid_reason(sh.Polygon(proj(*edge.T))))
  out.append(edge)
 print('sym',np.array_equal(np.unique(out[0],axis=0),np.unique(out[1],axis=0)))
 return raw,pick,out


def surface(x,s):
 u=s-20+B(x)-T(x)
 # Circular section tangent to both adjoining faces.
 r=1.06-.27*step((-104-x)/6)
 a=np.clip(u,-r,r)
 setback=r-.5*(a+np.sqrt(2*r*r-a*a))
 z=T(x)-setback+np.minimum(u+r,0)
 return np.c_[x,z+20-s,z]
def patch(edge):
 E=proj(*edge.T)
 poly=sh.Polygon(E);assert poly.is_valid
 sh.prepare(poly)
 b=np.arange(-111.81,-100.82,.095)
 xx,u=np.meshgrid(b,np.r_[np.arange(-5.5,-1.16,.105),np.arange(-1.16,1.17,.049),np.arange(1.21,5.61,.105)])
 xy=np.c_[xx.ravel(),(T(xx)-B(xx)+20+u).ravel()]
 xy=xy[sh.contains_xy(poly,*xy.T)]
 tree=cKDTree(E)
 xy=xy[tree.query(xy)[0]>.095]
 P=np.vstack([E,xy])
 tri=Delaunay(P).simplices
 # Recover constraints at the irregular boundary.
 lookup={tuple(q):i for i,q in enumerate(P)}
 from shapely.ops import split
 pairs=set(map(tuple,np.sort(tri[:,[[0,1],[1,2],[2,0]]].reshape(-1,2),axis=1)))
 for a,b in zip(np.arange(len(E)),np.roll(np.arange(len(E)),1)):
  if (min(a,b),max(a,b)) in pairs:continue
  line=sh.LineString(P[[a,b]])
  mid=P[tri]
  k=np.flatnonzero((mid[:,:,0].min(1)<=max(P[a,0],P[b,0]))&(mid[:,:,0].max(1)>=min(P[a,0],P[b,0])))
  touch=k[sh.crosses(line,sh.polygons(P[tri[k]]))]
  if not len(touch):continue
  region=sh.union_all(sh.polygons(P[tri[touch]]))
  parts=split(region,line)
  assert len(parts.geoms)==2,(a,b,len(touch))
  new=[[lookup[tuple(q)] for q in list(sh.orient_polygons(f).exterior.coords)[:3]] for part in parts.geoms for f in sh.constrained_delaunay_triangles(part).geoms]
  tri=np.vstack([np.delete(tri,touch,0),new])
 tri=tri[sh.contains_xy(poly,*P[tri].mean(1).T)]
 assert len(tri)==2*len(xy)+len(E)-2
 v=surface(*xy.T)

 import vtk
 reader=vtk.vtkSTLReader();reader.SetFileName(str(src));reader.Update()
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(reader.GetOutput());loc.BuildLocator()
 x,y,z=v.T
 u=xy[:,1]-20+B(x)-T(x)
 d=sh.distance(sh.points(xy),poly.boundary)
 w=step((x+111.7)/1.10)*step((-101.23-x)/1.95)*step((5.27-abs(u))/1.99)*step(d/.78)
 for i in np.flatnonzero(w<1):
  points=vtk.vtkPoints()
  vec=np.array([0.,3.,3.])
  loc.IntersectWithLine(v[i]+vec,v[i]-vec,.000001,points,vtk.vtkIdList(),vtk.vtkGenericCell())
  assert points.GetNumberOfPoints()
  v[i,1:]+=(points.GetPoint(0)[2]-v[i,2])*(1-w[i])
 return np.vstack([edge,v]),tri
if __name__=='__main__':
 raw,pick,out=boundary()
 assert np.array_equal(np.unique(out[0],axis=0),np.unique(out[1],axis=0))
 v,f=patch(out[0])
 seg=t.Trimesh(np.vstack([v,v*[1,-1,1]]),np.vstack([f[:,[0,2,1]],f+len(v)]),process=False)
 data=bytes(80)+struct.pack('<I',len(raw)-pick.sum()+len(seg.faces))+raw[~pick].tobytes()+seg.export(file_type='stl')[84:]
 Path('out/V152-shell.stl').write_bytes(data)
 print('Unchanged V151 triangles',len(raw)-pick.sum(),'new triangles per side',len(f))
