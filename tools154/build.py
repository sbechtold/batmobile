from records import *
import trimesh as t,hashlib,struct
from scipy.interpolate import CubicSpline as CS
from scipy.spatial import cKDTree,Delaunay
import shapely as sh
src=Path('out/V153-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='324fbc061049a2878ab002754723281d0c4e58d986edbd88f6ef5870d0529808'
def step(u):
 u=np.clip(u,0,1)
 return u*u*(3-2*u)
def masks(x,y,z):
 r=np.hypot(y,z-17.9)
 return [(y>16.5)&(y<33)&(z>.32)&(z<15)&(x<-105)&(x< -110.05+.79*np.maximum(z-10,0)+.82*np.maximum(y-27,0)),
 (r>10.76)&(r<18.3)&(y<16.42)&(z>.06)&(z<32.52)&(x< -89.06)&(x> -110.7)&(x> -111+np.maximum(z-6,0)*.6)]
def loops(p):
 v,f=np.unique(p.reshape(-1,3),axis=0,return_inverse=True)
 f=f.reshape(-1,3)
 e=f[:,[[0,1],[1,2],[2,0]]].reshape(-1,2)
 _,ix,c=np.unique(np.sort(e,axis=1),axis=0,return_index=True,return_counts=True)
 e=e[ix[c==1]]
 d=dict(e);L=[]
 while d:
  l=[next(iter(d))]
  while l[-1] in d:l.append(d.pop(l[-1]))
  L.append(v[l[:-1]].astype(float))
 for b in sorted(L,key=len,reverse=True)[:6]:
  if len(b):print(len(b),b.min(0).round(2),b.max(0).round(2),sh.is_valid_reason(sh.Polygon(b[:,1:])) if len(b)>2 else '-')
 print(len(e),len(np.unique(e)),len(L))
 return sorted(L,key=len,reverse=True)
import triangle,vtk
from scipy.interpolate import PchipInterpolator
def patch(L,xy,depth,holes=False,corner=False):
 b=np.vstack(L);E=b[:,1:]
 poly=sh.Polygon(L[0][:,1:],[q[:,1:] for q in L[1:]])
 assert poly.is_valid
 sh.prepare(poly)
 pick=sh.contains_xy(poly,*xy.T)&(cKDTree(E).query(xy)[0]>.048)
 xy=xy[pick];depth=depth[pick]
 boundary=np.arange(len(b))
 q=dict(vertices=np.vstack([E,xy]),segments=np.c_[boundary,np.concatenate([np.roll(k,1) for k in np.split(boundary,[len(L[0])])])])
 if holes:q['holes']=[[0,17.9]]
 g=triangle.triangulate(q,'pQY')
 assert len(g['vertices'])==len(q['vertices'])
 d=sh.distance(sh.points(xy),sh.LineString(np.vstack([L[0],L[0][:1]])[:,1:]))
 w=step(d/np.where(xy[:,1]>12,1.45,.86)) if not holes else step(d/1.55)
 if corner:w=step(d/.73)
 elif not holes:
  y,z=xy.T
  w*=step((32.95-y)/2.75)*step((z-.34)/1.20)*step((y-16.45-.115*z)/1.12)
  w=np.maximum(w,step((y-18.06-.14*(z-6))/1.04)*step((30.4-y)/.95)*step((z-3)/1.5)*step((10.4-z)/1.5))
 for j in np.flatnonzero(w<1):
  y,z=xy[j];p=vtk.vtkPoints()
  loc.IntersectWithLine([-120,y,z],[-80,y,z],1e-7,p,vtk.vtkIdList(),vtk.vtkGenericCell())
  assert p.GetNumberOfPoints()
  depth[j]=depth[j]*w[j]-p.GetPoint(0)[0]*(1-w[j])
 return np.vstack([b,np.c_[-depth,xy]])[g['triangles'][:,[0,2,1]]]
def lamps(L):
 y,z=np.mgrid[16.55:33:.069,.3:15:.062].reshape(2,-1)
 # Rolled front wall, easing into the sloping fender top.
 h=CS([16,18,22,25,27,28,29,30,32,33],[111.30,111.55,111.85,111.74,111.37,111.04,110.52,109.87,108.48,107.72])(y)
 h+=.27*step((z-6)/3)+.35*np.exp(-((z-9.35)/.82)**2)*step((31-y)/4)
 h+=.82*step((4.37-z)/1.12)-.41*step((1.55-z)/1.25)
 h-=.28*np.exp(-((z-4.12)/.28)**2)*step((33-y)/3)
 top=112.56-.84*(z-10)-.065*(z-10)**2
 h-=.5*(h-top+np.sqrt((h-top)**2+.36))*step((z-7.5)/2)
 # Recess, reveal and inset lens following the sweep of the wing.
 u=z-6.65-.047*(y-23)-.024*np.maximum(y-25,0)**2
 v=y-23.58-.205*u
 A=abs(v)-4.97;B=abs(u)-1.055
 s=np.hypot(np.maximum(A,0),np.maximum(B,0))+np.minimum(np.maximum(A,B),0)-.55
 h-=PchipInterpolator([-20,-1,-.75,-.55,-.38,-.20,.09,.34,20],[.45,.46,.52,.84,1.15,1.16,.135,0,0])(s)
 return patch(L,np.c_[y,z],h)
def surround(L):
 a=np.linspace(-np.pi,np.pi,600,endpoint=False)
 X,Y,Z=L[1].T
 def interp(v):return np.interp(a,np.arctan2(Y,Z-17.9),v,period=np.pi*2)
 ri=interp(np.hypot(Y,Z-17.9));hi=interp(-X)
 ca=np.cos(a);d=np.arccos(ca)*180/np.pi
 def profile(v):return CS([0,20,45,70,90,110,135,150,180],v,bc_type='clamped')(d)
 radius=profile([12.14,12.23,12.53,12.96,13.07,12.82,12.46,12.67,13.31])
 front=profile([92.16,92.38,93.48,95.31,97.49,100.44,104.04,106.48,109.63])
 width=profile([1.61,1.75,2.09,2.34,2.34,2.33,2.30,2.37,2.49])
 rim=radius+width
 rise=profile([.08,.1,.18,.29,.33,.44,.68,.76,.4])
 # Smooth bellmouth, controlled highlight on the rolled leading edge.
 rows=[]
 def add(r,h):rows.append(np.stack([r*np.sin(a),17.9+r*ca,h],1))
 for t0 in np.linspace(0,1,65)[1:]:
  start=ri+(profile([11.79,11.81,11.87,11.96,11.99,11.95,11.57,11.48,11.45])-ri)*step(t0/.127)
  add(start+(radius-.30-start)*(.37*t0+.63*t0**2),hi+(front-.56-hi)*t0)
 for u in np.linspace(0,1,14)[1:]:
  add(radius-.30+.13*u+.38*u*u,front-.56+.99*u-.43*u*u)
 for u in np.linspace(0,1,22)[1:]:
  add(radius+.21+(width-.63)*u,front+rise*u+.07*np.sin(np.pi*u))
 for u in np.linspace(.05,4.35,87):
  add(rim-.42+u,front+rise+.03*u-.5*(u-.32+np.sqrt((u-.32)**2+.065))*(.52+.27*ca))
 p=np.vstack(rows)
 return patch(L,p[:,:2],p[:,2],True)
def corner(L):
 from scipy.ndimage import gaussian_filter
 y,z=np.mgrid[32:39.8:.06,.01:4.91:.06]
 dep=np.zeros_like(y)
 for j in np.ndindex(y.shape):
  p=vtk.vtkPoints()
  loc.IntersectWithLine([-120,y[j],z[j]],[-80,y[j],z[j]],1e-7,p,vtk.vtkIdList(),vtk.vtkGenericCell())
  dep[j]=-p.GetPoint(0)[0]
 h=gaussian_filter(dep,(7,4.5))
 return patch(L,np.c_[y.ravel(),z.ravel()],h.ravel(),corner=True)
def run():
 global loc
 reader=vtk.vtkSTLReader();reader.SetFileName(str(src));reader.Update()
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(reader.GetOutput());loc.BuildLocator()
 raw=records(src);p=pts(raw);x,y,z=p.transpose(2,0,1)
 l,c=[m.all(1) for m in masks(x,abs(y),z)]
 j=lamps(loops(p[l&(y[:,0]>0)]))
 e=((abs(y)>33.1)&(abs(y)<38.75)&(z>.04)&(z<3.92)&(x< -100)).all(1)
 j=np.vstack([j,corner(loops(p[e&(y[:,0]>0)]))])
 l|=e
 k=surround(loops(p[c]))
 f=np.vstack([j,j[:,[0,2,1]]*[1,-1,1],k])
 seg=t.Trimesh(f.reshape(-1,3),np.arange(f.size//3).reshape(-1,3),process=False)
 data=bytes(80)+struct.pack('<I',len(raw)-(l|c).sum()+len(f))+raw[~(l|c)].tobytes()+seg.export(file_type='stl')[84:]
 Path('out/front154.stl').write_bytes(data)
if __name__=='__main__':run()
