from records import *
import trimesh as t,shapely as sh,hashlib,struct
from scipy.spatial import Delaunay,cKDTree
from scipy.interpolate import CubicSpline,RectBivariateSpline
from scipy.ndimage import gaussian_filter
import vtk
src=Path('out/V147-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='af47c028cd356ea5b95015a4f9318556422164b323ed056ff169989b65c18251'
def step(t):
 t=np.clip(t,0,1)
 return t**3*(10+t*(-15+6*t))
def dist(x,y):
 u=-14.9855+.0042*y*y-x+11.02
 v=y-22.3498+.0033*np.maximum(0,x-8)**2+11.02
 d=np.hypot(np.maximum(u,0),np.maximum(v,0))+np.minimum(0,np.maximum(u,v))-11.02
 return np.maximum(d,x-26.43)+np.maximum(1.2-abs(d-x+26.43),0)**2/4.8
def mask(x,y,z):
 return (dist(x,y)>.087-.484*step((x+10)/3)*step((25.2-x)/2.8))&(x>-12.8)&(x<34.9)&(y>18.75+.99*step((x-20)/8))&(y<28.28)&(z>26.79)&(z<39.65)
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
def apron(x,y):
 # Fit one continuous panel with the glass, groove and body returns excluded.
 X=np.arange(-20,41,.16);Y=np.arange(16,32,.10)
 U,V=np.meshgrid(X,Y,indexing='ij')
 Z=np.array([[old(i,j) for j in Y] for i in X])
 D=dist(U,V)
 wt=step((D-.39)/.38)*step((V-18.55)/1.4)
 # Extend the outer tangent through the blend region using weighted local planes.
 def smooth(A):return gaussian_filter(A,(1.53/.16,.93/.1))
 A=np.stack([np.ones_like(U),U-8,V-23],axis=2)
 M=np.stack([np.stack([smooth(wt*f*g) for g in A.transpose(2,0,1)],axis=2) for f in A.transpose(2,0,1)],axis=2)
 R=np.stack([smooth(wt*f*Z) for f in A.transpose(2,0,1)],axis=2)
 params=np.linalg.solve(M+np.eye(3)*1e-9,R[...,None])[...,0]
 fit=(A*params).sum(2)
 guide=RectBivariateSpline(X,Y,gaussian_filter(fit,(4,2.5)))
 d=dist(x,y)
 z=guide.ev(x,y)
 # Use a smaller smoothing radius at the steep rear return.
 back=RectBivariateSpline(X,Y,gaussian_filter(Z,(4,4.2))).ev(x,y)
 z+=(back-z)*step((x-21)/5.25)*step((26.5-y)/4.0)
 z+=.07*np.exp(-((x-16)/6)**2)*step((25.8-y)/2.9)
 # Give the outer edge of the original reveal a continuous rolled return.
 s=np.clip((d-.14)/.40,0,1)
 orig=np.array([old(i,j) for i,j in zip(x,y)])
 fall=step((x+12.1)/3.45)*step((34.15-x)/5.8)*step((y-18.86-1.1*step((x-20)/8))/1.58)*step((27.92-y)/2.5)*step((39.35-orig)/2.2)
 fall*=1-.8*step((x-24.3)/2)*step((29.5-x)/2)*step((22.5-y)/1.36)
 result=orig+fall*(s*s*(3-2*s))*(z-orig)
 # Filter only in the longitudinal direction along equal offsets of the groove.
 xg=np.arange(-11,26,.10)
 offsets=np.arange(-.46,.34,.022)
 def at(p,u):
  lo,hi=16.,24.
  for _ in range(25):
   mid=(lo+hi)/2
   if dist(p,mid)<u:lo=mid
   else:hi=mid
  return old(p,mid)
 lines=np.array([[at(p,u) for u in offsets] for p in xg])
 seam=RectBivariateSpline(xg,offsets,gaussian_filter(lines,(5,.85)))
 t=step((x+9.4)/3.2)*step((24.85-x)/2.75)*step((d+.39)/.12)*step((.235-d)/.18)
 return result+t*(seam.ev(x,d)-result)
def grid(edge):
 import contourpy
 poly=sh.Polygon(edge[:,:2]);sh.prepare(poly)
 x,y=np.meshgrid(np.arange(-13,35,.175),np.arange(18,28.5,.115))
 d=dist(x,y)
 cg=contourpy.contour_generator(x=x,y=y,z=d)
 curves=[]
 for h in [-.36,-.315,-.275,-.237,-.198,-.158,-.114,-.069,-.017,.047,.106,.154,.195,.243,.302,.364,.428,.49,.55,.623,.714,.838]:
  for line in cg.lines(h):
   p=sh.LineString(line)
   curves.append(sh.get_coordinates(sh.line_interpolate_point(p,np.arange(0,p.length,.10))))
 xy=np.vstack([np.c_[x[d>.94],y[d>.94]],*curves])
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
 Path('out/V148-shell.stl').write_bytes(out)
 print(hashlib.sha256(out).hexdigest())
