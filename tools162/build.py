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
def seam(y):return 54.21+.0129*y*y+.000047*y**4
def select(p):
 x,y,z=p.transpose(2,0,1)
 s,u,h=project(x,abs(y),z)
 d=s-seam(u)
 arc=(u<16.7)&(d>-2.07)&(d<1.27+step(u/9)*.9)&(h>78.12-.021*u*u)
 side=(s>29)&(s<82.1)&(u>15.32+3.92*step((s-59)/11))&(u<np.minimum(23.5,21.55+2.1*step((s-34)/4)))&(h>np.minimum(.73*s+32,72))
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
 pos=curve([29,36,44,51,58,64,70,74,78,82],[20.60,20.61,20.72,20.92,21.05,21.12,21.09,20.91,20.36,19.36])
 m=curve([29,38,45,52,58,63,67,72,76,80,82],[.89,1.11,1.06,.87,.78,.84,1.18,1.91,2.58,1.8,1.05])
 # Tangent circular fillet between the fender top and the inset wall.
 a=.088
 R=.86;phi=np.arctan(m);theta=np.arctan(a)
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
 strength=step((s-30)/6)*step((81.7-s)/4.8)*step((22.97-u)/1.24)
 wall=step((u-15.63)/1.42)*step((63.9-s)/3.05)
 mix=step((u-(pos-2.32+.68*step((s-64)/7)))/1.34)
 blend=wall+(1-wall)*mix
 target=top+step((63.9-s)/3.05)*(valley-top)
 return (target-h)*strength*blend

def make(edge,p):
 B=np.stack(project(*edge.T)[:2],axis=1)
 poly=sh.Polygon(B)
 assert poly.is_valid
 sh.prepare(poly)
 j,k=np.mgrid[29:82.2:.097,15.31:23.6:.073]
 u,d=np.mgrid[0:16.74:.065,-2.12:2.26:.043]
 g=np.vstack([np.c_[j.ravel(),k.ravel()],np.c_[(seam(u)+d).ravel(),u.ravel()]])
 g=g[sh.contains_xy(poly,*g.T)]
 g=g[sh.distance(sh.points(g),poly.boundary)>.059]
 a,b=cKDTree(g).query_pairs(.033,output_type='ndarray').T
 g=np.delete(g,np.unique(a),axis=0)
 h0=original(np.ascontiguousarray(np.stack(project(*p.astype(float).transpose(2,0,1)),axis=2)))
 s,u=g.T;h=np.array([h0(i,j) for i,j in g])
 # A narrow seam follows the outside of the front cone. Keep the inner throat fixed.
 d=(s-seam(u))/np.sqrt(1+(.0258*u+.000188*u**3)**2)
 bead=step((16.05-u)/1.72)
 seam_cut=.33*step((.36-abs(d))/.213)
 taper=.16*step((d+1.94)/1.61)*step((.55-d)/.67)
 crown=.095*np.exp(-((d-.64)/.31)**2)
 dh=shoulder(s,u,h)*step((u-15.48)/1.2)+(crown-seam_cut-taper)*bead
 dist=sh.distance(sh.points(g),poly.boundary)
 h+=dh*step(dist/.38)
 v=np.c_[-.8*s-.6*h,u,.8*h-.6*s]
 P=np.vstack([B,g,g[u>0]*[1,-1]])
 V=np.vstack([edge,v,v[u>0]*[1,-1,1]])
 ix=np.arange(len(B))
 T=triangle.triangulate(dict(vertices=P,segments=np.c_[ix,np.roll(ix,1)]),'pQY')
 assert len(T['vertices'])==len(P)
 print('displacement',dh.min(),dh.max())
 return V[T['triangles'][:,[0,2,1]]]
if __name__=='__main__':
 raw=records(src);p=pts(raw)
 mask=select(p);l=loops(p[mask]);assert len(l)==1
 f=make(l[0],p[mask])
 seg=t.Trimesh(f.reshape(-1,3),np.arange(f.size//3).reshape(-1,3),process=False)
 Path('out/V162-shell.stl').write_bytes(bytes(80)+struct.pack('<I',(~mask).sum()+len(f))+raw[~mask].tobytes()+seg.export(file_type='stl')[84:])
 print('unchanged',(~mask).sum(),'new',len(f))
