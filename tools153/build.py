from scipy.interpolate import CubicSpline as CS
from records import *
import trimesh as t,hashlib,struct
import shapely as sh
from scipy.spatial import Delaunay,cKDTree
src=Path('out/V152-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='77f9a9269ddeebcce35c9304739400baa2513ffb7320d3a11b46d1443829514a'
def step(v):
 v=np.clip(v,0,1)
 return v*v*(3-2*v)
H=10.15
R=15.362
K=15.46/R
def rad(x,z):return np.hypot(x+72.12,np.maximum(z-H,0)/K)
def mask(x,y,z):
 r=rad(x,z)
 return (y>24.71)&(z>.16)&(r>6.3)&((r<18.43)|((x>-56)&(x<-41.3)&(z<13.85)&(y>38.8)&(z>1.14)))&((r<15.98)|(y>38.72))
def boundary():
 raw=records(src)
 p=pts(raw)
 x,y,z=p.transpose(2,0,1)
 pick=mask(x,abs(y),z).all(1)&(z.max(1)>.00001)
 out=[]
 for side in [1,-1]:
  part=p[pick&(side*y[:,0]>0)].copy()
  part[:,:,1]*=side
  v,f=np.unique(part.reshape(-1,3),axis=0,return_inverse=True)
  f=f.reshape(-1,3)
  e=f[:,[[0,1],[1,2],[2,0]]].reshape(-1,2)
  _,ix,c=np.unique(np.sort(e,axis=1),axis=0,return_index=True,return_counts=True)
  e=e[ix[c==1]]
  print(v[np.unique(e,return_counts=True)[0][np.unique(e,return_counts=True)[1]>2]])
  print("faces",len(f),'boundary',len(e),'unique',len(np.unique(e)))
  d=dict(e);loops=[]
  while d:
   loop=[next(iter(d))]
   while loop[-1] in d:loop.append(d.pop(loop[-1]))
   loops.append(v[loop[:-1]])
  edge=max(loops,key=len).astype(float)
  print('loops',len(loops),len(edge),edge.min(0),edge.max(0))
  out.append(edge)
 print('sym',np.array_equal(np.unique(out[0],axis=0),np.unique(out[1],axis=0)))
 return raw,pick,out


D=25.07
def proj(x,y,z):
 r=rad(x,z)
 f=.46*(y-D)/r
 return np.stack([(x+72.12)*(1+f),z+np.maximum(0,z-H)*f],axis=-1)
# V151 skin behind the rim, before the local blends.
X=[-108,-106,-102,-98,-94,-90,-86,-80,-72,-66,-60,-55,-50,-42,-34,-25,-15,-5,5,15]
T=CS(X,[13.94,15.55,18.66,21.64,24.36,26.66,28.14,29.7,30.24,29.95,29.43,29.09,28.84,28.5,28.23,28.06,28.09,28.63,29.45,30.61])
B=CS(X,[33.28,35.35,38.42,40.04,40.98,41.31,41.54,41.92,42.04,41.98,41.78,41.46,40.98,40.07,39.28,38.38,37.45,36.62,35.95,35.4])
def original(x,z):
 u=step((x+86)/31)
 a=z-(13+5*np.exp(-((x+73)/16)**2))
 y=B(x)-(.0028+.002*step((x+102)/12))*np.maximum(a,0)**2-.00145*np.minimum(a,0)**2
 y=y*(1-u)+(B(x)-(.038+.07*step((x+52)/40))*(z-10)-.00235*(z-10)**2)*u
 y+=.45*step((-x-89)/6)*step((4.6-z)/1.6)
 sill=step((x+64)/7)*step((6.18+.21*(x+53)-z)/1.82)
 y+=.47*step((x+34)/25)*step((z-9)/10)
 return y+(42.63-y)*sill-.45*np.exp(-np.maximum(0,z)/.26)
def skin(x,z):
 y=original(x,z)
 # Carry a single diagonal up from the wheel into the original rocker.
 h=4.02+.184*(x+56.76)
 base=41.45-.109*(x+55)-.038*(z-10)-.00235*(z-10)**2
 base-=.26*step((x+55)/7)*step((12.4-z)/5)
 base+=(42.65-base)*(.5-.5*np.tanh((z-h)/.51))
 y+=(base-y)*step((x+59)/2)*step((14-z)/3.1)
 return y-.24*np.exp(-np.maximum(0,z-.28)/.24)
def rings():
 b=np.r_[.365,.46,.58,.72,.88,np.arange(1,10.14,.117)]
 a=np.linspace(np.pi,0,331)
 u=np.r_[-np.ones(len(b)),np.cos(a),np.ones(len(b))]
 v=np.r_[np.zeros(len(b)),np.sin(a)*K,np.zeros(len(b))]
 Z=np.r_[b,np.full(len(a),H),b[::-1]]
 def xyz(r,y):
  return np.c_[-72.12+r*u,np.broadcast_to(y,u.shape),Z+r*v]
 banks=[]
 for r in np.r_[np.arange(6.25,14.8,.36),14.96,15.16,15.29]:
  banks.append(xyz(r,D+.14*step((.95-Z-r*v)/.63)*step((r-13.48)/.89)))
 w=.45
 far=skin(-72.12+R*u,Z+R*v)-w
 for f in np.r_[0,.006,.016,.032,np.linspace(.065,.96,22),.984,.994]:
  banks.append(xyz(R,(D+.14*step((.95-Z-R*v)/.63))*(1-f)+far*f))
 for theta in np.linspace(0,np.pi/2,17):
  r=R+w*(1-np.cos(theta))
  banks.append(xyz(r,skin(-72.12+r*u,Z+r*v)-w*(1-np.sin(theta))))
 for r in np.r_[R+w+.065,np.arange(15.98,18.57,.14)]:
  banks.append(xyz(r,skin(-72.12+r*u,Z+r*v)))
 x,z=np.meshgrid(np.arange(-53.45,-41.21,.143),np.arange(1.09,14.1,.104))
 x=x.ravel();z=z.ravel()
 k=rad(x,z)>18.65
 banks.append(np.c_[x[k],skin(x[k],z[k]),z[k]])
 return np.vstack(banks)
def patch(edge):
 E=proj(*edge.T)
 poly=sh.Polygon(E);assert poly.is_valid
 sh.prepare(poly)
 v=rings()
 x,y,z=v.T
 # Taper the far end and the upper edge of the repaired sill into the original.
 import vtk
 reader=vtk.vtkSTLReader();reader.SetFileName(str(src));reader.Update()
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(reader.GetOutput());loc.BuildLocator()
 blend=step((x+47.6)/5.62)
 blend=np.maximum(blend,step((z-10.67)/2.62)*step((x+55.84)/1.95)*step((15-z)/1.3))
 for i in np.flatnonzero((blend>0)&(y>39)&(x>-55.84)):
  points=vtk.vtkPoints()
  loc.IntersectWithLine([x[i],47,z[i]],[x[i],37,z[i]],.000001,points,vtk.vtkIdList(),vtk.vtkGenericCell())
  if points.GetNumberOfPoints():y[i]+=blend[i]*(points.GetPoint(0)[1]-y[i])
 xy=proj(*v.T)
 sel=sh.contains_xy(poly,*xy.T)&(sh.distance(sh.points(xy),poly.boundary)>.038)
 xy=xy[sel];v=v[sel]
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
 return np.vstack([edge,v]),tri
if __name__=='__main__':
 raw,pick,out=boundary()
 assert np.array_equal(np.unique(out[0],axis=0),np.unique(out[1],axis=0))
 v,f=patch(out[0])
 seg=t.Trimesh(np.vstack([v,v*[1,-1,1]]),np.vstack([f[:,[0,2,1]],f+len(v)]),process=False)
 data=bytes(80)+struct.pack('<I',len(raw)-pick.sum()+len(seg.faces))+raw[~pick].tobytes()+seg.export(file_type='stl')[84:]
 Path('out/arch153.stl').write_bytes(data)
 print('Unchanged V152 triangles',len(raw)-pick.sum(),'new triangles per side',len(f))
