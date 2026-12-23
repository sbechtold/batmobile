from records import *
import trimesh as t,shapely as sh,struct,triangle,vtk
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline as CS
src='out/V161-shell.stl'
def step(t):
 t=np.clip(t,0,1)
 return t*t*(3-2*t)
def project(x,y,z):
 return -.8*x-.6*z,y,.8*z-.6*x
def seam(y):return 50.78+.018*y*y+.000084*y**4
def select(p):
 x,y,z=p.transpose(2,0,1)
 s,u,h=project(x,abs(y),z)
 d=s-seam(u)
 arc=(u<16.7)&(d>-2.8)&(s<55.43+.026*u*u+.000015*u**4)&(h>76.4-.022*u*u)&(-x>85.04+.0114*u*u)&(z>28.4-.014*u*u)
 side=(s>29)&(s<82.1)&(z>10.15)&(u>15.32+2.18*step((s-59)/8))&(u<np.minimum(23.5,21.55+2.1*step((s-34)/4)))&(h>np.minimum(.73*s+32,69.4+2.7*step((s-76)/5)))
 m=(arc|side).all(1)
 ids=np.flatnonzero(m)
 from scipy.sparse import coo_matrix
 from scipy.sparse.csgraph import connected_components
 v,f=np.unique(p[ids].reshape(-1,3),axis=0,return_inverse=True)
 f=f.reshape(-1,3)
 g=coo_matrix((np.ones(f.size),(f.ravel(),np.roll(f,1,axis=1).ravel())),shape=(len(v),len(v)))
 _,groups=connected_components(g,directed=False)
 m[ids]=groups[f[:,0]]==np.bincount(groups).argmax()
 return m
def loops(part):
 v,f=np.unique(part.reshape(-1,3),axis=0,return_inverse=True)
 f=f.reshape(-1,3)
 e=f[:,[[0,1],[1,2],[2,0]]].reshape(-1,2)
 _,ix,c=np.unique(np.sort(e,axis=1),axis=0,return_index=True,return_counts=True)
 e=e[ix[c==1]]
 print(len(f),len(e),len(np.unique(e)))
 d=dict(e);ls=[]
 while d:
  l=[next(iter(d))]
  while l[-1] in d:l.append(d.pop(l[-1]))
  ls.append(v[l[:-1]].astype(float))
 ls.sort(key=len,reverse=True)
 print('loops',len(ls))
 for a in ls[:4]:print(len(a),a.min(0),a.max(0),sh.is_valid_reason(sh.Polygon(np.stack(project(*a.T)[:2],axis=1))) if len(a)>2 else 'line')
 return ls
def original(p):
 import vtk
 from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
 points=vtk.vtkPoints();points.SetData(numpy_to_vtk(p.reshape(-1,3),deep=1))
 faces=vtk.vtkCellArray();faces.SetCells(len(p),numpy_to_vtkIdTypeArray(np.c_[np.full(len(p),3),np.arange(p.size//3).reshape(-1,3)].ravel(),deep=1))
 surf=vtk.vtkPolyData();surf.SetPoints(points);surf.SetPolys(faces)
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(surf);loc.BuildLocator()
 def sample(x,y):
  q=vtk.vtkPoints();loc.IntersectWithLine([x,y,90],[x,y,48],1e-7,q,vtk.vtkIdList(),vtk.vtkGenericCell())
  assert q.GetNumberOfPoints(),(x,y)
  return q.GetPoint(0)[2]
 return sample
def shoulder(s,u,h):
 # Heights and slopes in a plane facing the nose and hood equally on both sides.
 def curve(knots,a):return CS(knots,a)(s)
 stations=np.arange(30,83,2)
 H=curve(stations,[58.76,60.52,62.28,64.01,65.68,67.29,68.76,70.05,71.15,72.06,72.85,73.56,74.24,74.85,75.29,75.50,75.59,75.63,75.66,75.69,75.7,75.72,75.74,75.76,75.75,75.68,75.55])
 pos=curve([29,36,44,51,58,64,70,74,77,80,82],[20.60,20.57,20.53,20.49,20.45,20.4,20.32,20.24,20.01,19.34,18.45])
 m=curve([29,38,45,52,58,63,67,72,76,80,82],[.89,1.11,1.06,.87,.78,.84,1.76,3.65,6.05,5.4,3.1])
 # Tangent circular fillet between the fender top and the inset wall.
 a=.088
 R=.71;phi=np.arctan(m);theta=np.arctan(a)
 span=R*np.tan((phi-theta)*.5)
 left=-span*np.cos(phi);right=span*np.cos(theta)
 offset=u-pos
 cx=right+R*np.sin(theta);cz=right*a-R*np.cos(theta)
 arc=cz+np.sqrt(np.maximum(0,R*R-(offset-cx)**2))
 top=H+a*(pos-22)+np.where(offset<left,m*offset,np.where(offset>right,a*offset,arc))
 # Blend the inboard slope into the original hood shoulder.
 C=curve(np.arange(30,65,2),[58.16,59.67,61.16,62.67,64.15,65.62,67.08,68.54,69.97,71.37,72.71,73.98,75.05,75.69,75.98,75.76,74.92,73.0])
 slope=curve([29,39,47,53,58,61,64],[.39,.43,.52,.69,.73,.53,.38])
 inside=C-slope*(u-16)
 valley=(inside+top+np.hypot(inside-top,.56))*.5
 strength=step((s-30)/6)*step((80.9-s)/6.9)*step((22.97-u)/1.24)
 wall=step((u-15.63)/1.42)*step((63.9-s)/3.05)
 # Measure across the bottom return in a tilted section, so the upright
 # wall and the flatter deck share a single tangent and cannot cross.
 tilt=.46*step((s-60.5)/5)
 hh=H+a*(pos-22)
 v=u-pos+tilt*(h-hh)
 k=m/(1+tilt*m);b=a/(1+tilt*a)
 w=.36+.26*step((s-62)/6)
 corner=hh+b*v+(k-b)*.5*(v-np.hypot(v,w))
 transition=step((s-60.8)/3.9)
 mix=step((u-17.55)/1.8)
 mix+=step((s-62)/3)*(1-mix)
 blend=(wall+(1-wall)*mix)*(1-step((s-60)/3)*(1-step((h-69.7)/2.76)))
 target=valley*(1-transition)+corner*transition
 return (target-h)*strength*blend,tilt

def make(edge,p):
 B=np.stack(project(*edge.T)[:2],axis=1)
 poly=sh.Polygon(B)
 assert poly.is_valid
 sh.prepare(poly)
 j,k=np.mgrid[29:82.2:.097,15.31:23.6:.073]
 u,d=np.mgrid[0:16.74:.071,-2.9:6.5:.058]
 g=np.vstack([np.c_[j.ravel(),k.ravel()],np.c_[(seam(u)+d).ravel(),u.ravel()]])
 g=g[sh.contains_xy(poly,*g.T)]
 g=g[sh.distance(sh.points(g),poly.boundary)>.059]
 a,b=cKDTree(g).query_pairs(.033,output_type='ndarray').T
 g=np.delete(g,np.unique(a),axis=0)
 h0=original(np.ascontiguousarray(np.stack(project(*p.astype(float).transpose(2,0,1)),axis=2)))
 s,u=g.T;h=np.array([h0(i,j) for i,j in g])
 # A narrow seam follows the outside of the front cone. Keep the inner throat fixed.
 d=(s-seam(u))/np.sqrt(1+(.036*u+.000336*u**3)**2)
 bead=step((16.05-u)/1.72)
 seam_cut=.33*step((.36-abs(d))/.213)
 taper=.14*step((d+1.14)/.99)*step((.45-d)/.52)
 crown=.105*step((d-.07)/.41)*step((2.68-d)/2.2)
 side,tilt=shoulder(s,u,h)
 dh=side*step((u-15.48)/1.2)+(crown-seam_cut-taper)*bead
 dist=sh.distance(sh.points(g),poly.boundary)
 dh*=step(dist/.45)
 h+=dh
 v=np.c_[-.8*s-.6*h,u-tilt*dh,.8*h-.6*s]
 P=np.vstack([B,g,g[u>0]*[1,-1]])
 V=np.vstack([edge,v,v[u>0]*[1,-1,1]])
 ix=np.arange(len(B))
 T=triangle.triangulate(dict(vertices=P,segments=np.c_[ix,np.roll(ix,1)]),'pQY')
 assert len(T['vertices'])==len(P)
 print('displacement',dh.min(),dh.max())
 return V[T['triangles'][:,[0,2,1]]]
def form(v):
 # Blend the outer cheeks into a narrower, shorter tip. Leave the fan and
 # inner supports fixed inside a radial keep-out and retain both mounting seats.
 x,y,z=v.T;u=abs(y);r=np.hypot(u,z-17.9);a=-x
 outside=step((r-8.3)/3.25)*step((17.86-u)/2.33)
 # Move the inner and outer faces of the lip together in plan.
 dx=CS([0,2.5,5,7.5,10,12,14,16,18],[1.92,2.19,2.93,3.66,3.57,2.88,1.85,.69,0],bc_type='clamped')(u.clip(0,18))
 dx*=step((a-94.18)/9.45)*step((21.3-z)/11.3)
 dy=step((a-93.31)/4.48)*step((z-6.1)/11)*step((29-z)/6.7)*step((u-6.7)/6.4)*1.14
 return np.stack([x+outside*dx,y+np.sign(y)*outside*dy,z],1)
def reshape(p):
 f=p.copy()
 x,y,z=p.transpose(2,0,1)
 q=((x<-91.25)&(abs(y)<17.86)&(np.hypot(y,z-17.9)>8.3)).any(1)
 f[q]=form(p[q].reshape(-1,3).astype(float)).reshape(-1,3,3)
 return f
if __name__=='__main__':
 raw=records(src);p=pts(raw)
 mask=select(p);l=loops(p[mask]);assert len(l)==1
 f=make(l[0],p[mask])
 q=reshape(p)
 extra=(q!=p).any((1,2))&~mask
 f=np.vstack([reshape(f.astype(np.float32)),q[extra]])
 mask|=extra
 seg=t.Trimesh(f.reshape(-1,3),np.arange(f.size//3).reshape(-1,3),process=False)
 Path('out/V163-shell.stl').write_bytes(bytes(80)+struct.pack('<I',(~mask).sum()+len(f))+raw[~mask].tobytes()+seg.export(file_type='stl')[84:])
 print('unchanged',(~mask).sum(),'new',len(f))
