from fill import *
from scipy.interpolate import CubicSpline as CS
from scipy.spatial import Delaunay,cKDTree
import shapely as sh,struct
src='out/blank151.stl'
def step(u):
 u=np.clip(u,0,1)
 return u*u*(3-2*u)
def inner(x):
 return np.interp(x,[-108,-104,-100,-34,-26,-22,-16,-12,14],[29.4,31.2,33,35.23,34.97,34.72,32,31.1,29.3])
def lower(x):
 return .12+step((x+54.4)/4.7)*(6.52+.21*(x+53))+3.21*step((x+2)/9)
def mask(x,y,z):
 return (x>-107.12)&(x<13.4)&(y>inner(x))&(z>lower(x))
def proj(x,y,z):
 return np.stack([x,z+(43-y)*(step((z-1)/13)*2.45-.15)],axis=-1)
def boundary():
 raw=records(src)
 p=pts(raw)
 x,y,z=p.transpose(2,0,1)
 pick=(mask(x,abs(y),z)|((x>-91.5)&(x<-53.4)&(abs(y)>42.96)&(z<1))).all(1)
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
X=[-108,-106,-102,-98,-94,-90,-86,-80,-72,-66,-60,-55,-50,-42,-34,-25,-15,-5,5,15]
T=CS(X,[13.94,15.55,18.66,21.64,24.36,26.66,28.14,29.7,30.24,29.95,29.43,29.09,28.84,28.5,28.23,28.06,28.09,28.63,29.45,30.61])
B=CS(X,[33.28,35.35,38.42,40.04,40.98,41.31,41.54,41.92,42.04,41.98,41.78,41.46,40.98,40.07,39.28,38.38,37.45,36.62,35.95,35.4])
def side(x,z):
 u=step((x+86)/31)
 a=z-(13+5*np.exp(-((x+73)/16)**2))
 y=B(x)-(.0028+.002*step((x+102)/12))*np.maximum(a,0)**2-.00145*np.minimum(a,0)**2
 y=y*(1-u)+(B(x)-(.038+.07*step((x+52)/40))*(z-10)-.00235*(z-10)**2)*u
 y+=.45*step((-x-89)/6)*step((4.6-z)/1.6)
 sill=step((x+64)/7)*step((6.18+.21*(x+53)-z)/1.82)
 y+=.47*step((x+34)/25)*step((z-9)/10)
 return y+(42.63-y)*sill-.45*np.exp(-np.maximum(0,z)/.26)
def surface(x,s):
 # Project through the roll using an oblique section through the side and top.
 lo=np.full_like(x,26.)
 hi=np.full_like(x,45.)
 for _ in range(29):
  y=(lo+hi)/2
  z=s-2.3*(43-y)
  dz=T(x)-z
  dy=side(x,z)-y
  r=1.06
  inside=(dy>0)&(dz>0)&(np.hypot(np.maximum(0,r-dy),np.maximum(0,r-dz))<=r)
  lo=np.where(inside,y,lo);hi=np.where(inside,hi,y)
 top=z
 lo=np.full_like(x,-1.)
 hi=np.full_like(x,18.)
 for _ in range(26):
  z=(lo+hi)/2
  y=side(x,z)
  a=proj(x,y,z)[:,1]<s
  lo=np.where(a,z,lo);hi=np.where(a,hi,z)
 a=top>14
 z=np.where(a,top,z)
 y=np.where(a,43+(top-s)/2.3,y)
 return np.c_[x,y,z]
def patch(edge):
 E=proj(*edge.T)
 poly=sh.Polygon(E);assert poly.is_valid
 sh.prepare(poly)
 x,s=np.meshgrid(np.arange(-107,13.4,.29),np.arange(.07,68,.34))
 b=np.arange(-107,13.4,.22)
 h=T(b)+2.3*(43-side(b,T(b)))
 xx,ds=np.meshgrid(b,np.arange(-2.7,4.3,.115))
 ds=ds+h
 u=s-T(x)-2.3*(43-side(x,T(x)))
 xy=np.vstack([np.c_[x[(u<-2.9)|(u>4.5)],s[(u<-2.9)|(u>4.5)]],np.c_[xx.ravel(),ds.ravel()]])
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
 delta=edge-surface(*E.T)
 d,j=tree.query(xy,k=6)
 wt=1/(d+.28)**2
 off=(wt[:,:,None]*delta[j]).sum(1)/wt.sum(1)[:,None]
 x,y,z=v.T
 blend=step((lower(x)+5-z)/3.7)*step((x+55)/4)
 blend=np.maximum(blend,step(1-d[:,0]/1.75))
 blend=np.maximum(blend,step((-x-103)/4)+step((x-9)/4))
 blend*=1-step((-x-57)/2)*step((x+89)/2)*step((2.4-z)/1.8)
 # Match the original side at the diagonal sill and at both ends.
 import vtk
 reader=vtk.vtkSTLReader();reader.SetFileName('out/V150-shell.stl');reader.Update()
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(reader.GetOutput());loc.BuildLocator()
 base=step((lower(x)+4.8-z)/3.6)*step((x+55)/4)
 end=np.maximum(step((-x-103)/3.3),step((x-6)/6.4))
 w=np.maximum(base,end)
 for i in np.flatnonzero((end>0)&(x>0)):
  u=v[i]
  vec=np.array([0.,1.,2.3])
  points=vtk.vtkPoints()
  loc.IntersectWithLine(u+vec*4,u-vec*4,.000001,points,vtk.vtkIdList(),vtk.vtkGenericCell())
  if points.GetNumberOfPoints():
   off[i]=np.array(points.GetPoint(0))-u
   blend[i]=end[i]
 v+=off*blend[:,None]
 # Enforce monotone parameter coordinates on the boundary blend.
 low=np.full_like(x,-2.)
 high=np.full_like(x,40.)
 for _ in range(30):
  mid=(low+high)/2
  take=proj(x,y,mid)[:,1]<xy[:,1]
  low=np.where(take,mid,low)
  high=np.where(take,high,mid)
 v[:,2]=np.maximum(0,mid)
 return np.vstack([edge,v]),tri
if __name__=='__main__':
 raw,pick,out=boundary()
 v,f=patch(out[0])
 print('patch',len(f))
 seg=t.Trimesh(np.vstack([v,v*[1,-1,1]]),np.vstack([f[:,[0,2,1]],f+len(v)]),process=False)
 data=bytes(80)+struct.pack('<I',len(raw)-pick.sum()+len(seg.faces))+raw[~pick].tobytes()+seg.export(file_type='stl')[84:]
 raw=np.frombuffer(bytearray(data),dtype='u1',offset=84).reshape(-1,50)
 q=pts(raw)
 x,y,z=q.transpose(2,0,1)
 fl=(abs(y)>43.19)&(z==0)&(x<-54)&(x>-90)
 y[fl]=np.sign(y[fl])*np.where(x[fl]<-72,41.24,42.59)
 raw[:,12:48]=q.reshape(-1,9).view('u1')
 Path('out/panel151.stl').write_bytes(data[:84]+raw.tobytes())
 m=t.load('out/panel151.stl')
 print(m.is_volume,m.is_winding_consistent,m.is_watertight,m.area_faces.min(),m.body_count)
