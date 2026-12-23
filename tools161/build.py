from records import *
import trimesh as t,shapely as sh,struct,triangle
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline as CS
src='out/V160-shell.stl'
def step(t):
 t=np.clip(t,0,1)
 return t*t*(3-2*t)
def cover(x,y):
 return np.hypot(np.maximum(x-56.,0),y-28.46)
def select(p,zone):
 x,y,z=p.transpose(2,0,1)
 x=-x
 if zone=='hood':
  y=abs(y)
  ok=(x>20.94)&(x<92.03+.010*y*y)&(y<17.8)&(z>26.12)&(z>29.5+.77*step((x-86)/2)-.015*y*y)&(z>26.1+step((x-75)/8)*.45)
 else:
  y=y*zone
  ok=(x>19.82)&(cover(x,y)<6.65+.80*step((x-56)/3.2))&(y<35.08)&(z>26.)
 return ok.all(1)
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
 for a in ls[:4]:print(len(a),a.min(0),a.max(0),sh.is_valid_reason(sh.Polygon(a[:,:2])) if len(a)>2 else 'line')
 return ls
def original(p):
 import vtk
 from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
 points=vtk.vtkPoints();points.SetData(numpy_to_vtk(p.reshape(-1,3),deep=1))
 faces=vtk.vtkCellArray();faces.SetCells(len(p),numpy_to_vtkIdTypeArray(np.c_[np.full(len(p),3),np.arange(p.size//3).reshape(-1,3)].ravel(),deep=1))
 surf=vtk.vtkPolyData();surf.SetPoints(points);surf.SetPolys(faces)
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(surf);loc.BuildLocator()
 def sample(x,y):
  q=vtk.vtkPoints();loc.IntersectWithLine([-x,y,38],[-x,y,24],1e-7,q,vtk.vtkIdList(),vtk.vtkGenericCell())
  assert q.GetNumberOfPoints(),(x,y)
  return q.GetPoint(0)[2]
 return sample
def box(x,y,w,h,r):
 a=abs(x)-w+r;b=abs(y)-h+r
 return np.hypot(a.clip(0),b.clip(0))+np.minimum(0,np.maximum(a,b))-r
def hood(x,y):
 # Longitudinal and transverse stations blend into the existing intake roll.
 from scipy.interpolate import RectBivariateSpline
 X=[20,30,40,52,64,74,80,86,89,91,92,93.5]
 Y=[0,4,8,12,14,16,18]
 data=[[31.11,30.84,30.41,29.64,29.1,28.53,28.0],
 [30.98,30.77,30.3,29.53,29.01,28.46,27.91],
 [31.04,30.84,30.31,29.46,28.93,28.32,27.71],
 [31.36,31.12,30.55,29.63,29.09,28.45,27.84],
 [31.85,31.57,30.91,29.84,29.23,28.54,27.94],
 [32.27,32.,31.26,29.99,29.24,28.46,27.88],
 [32.62,32.31,31.49,30.12,29.29,28.34,27.56],
 [32.91,32.56,31.67,30.17,29.14,27.98,26.81],
 [32.68,32.36,31.56,30.09,28.95,27.43,26.22],
 [32.11,31.84,31.01,29.52,28.39,26.58,25.23],
 [31.63,31.3,30.54,29.03,27.91,25.98,24.6],
 [30.64,30.1,29.1,27.92,26.94,24.67,23.35]]
 A=np.array(data)
 z=RectBivariateSpline(X,[-8,-4]+Y,np.c_[A[:,2:0:-1],A]).ev(x,y)
 # Center bead tapers into the nose, with a soft shoulder and two fine reveals.
 s=step((80.8-x)/6.5)
 z+=s*(.39*step((1.39-y)/.64)-.145*step((.35-abs(y-1.52))/.24))
 a=x-.0114*y*y
 d=box(abs(a-82.65)-1.34,y-9.47,.59,5.23,.24)
 z-=.91*step((.02-d)/.21)
 return z
def outline(x,y):
 return np.maximum(22.32-x,cover(x,y)-5.62)
def deck(x,y):
 u=y-28.46
 z=CS([19,25,33,44,53,63],[27.91,27.83,27.95,28.42,28.85,29.33])(x)+(.039-.00032*(x-25))*u-.0022*u*u
 return z
def panel(x,y):
 u=y-28.46
 z=deck(x,y)
 d=outline(x,y)
 z+=.095*step(-d/.55)-.52*step((.43-abs(d))/.235)
 # Six transverse louvers on a shallow recessed bed.
 z-=.14*step(-box(x-34.74,u,7.69,3.65,.43)/.24)
 a=x-34.74
 q=a-2.24*np.clip(np.round(a/2.24-.5)+.5,-2.5,2.5)
 l=box(q,u,.76,3.05,.34)
 z+=step(-l/.24)*(.32+.28*step((q+.61)/1.12))
 z-=.34*step(-box(q+.85,u,.335,2.93,.22)/.18)
 # Paired slots and a small center latch at the round end of each cover.
 z-=.64*step(-box(x-56.45,abs(u)-1.79,1.94,.49,.38)/.19)
 z-=.22*step(-box(x-58.19,u,.94,1.57,.42)/.21)
 z+=.5*step(-box(x-58.25,u,.61,1.01,.25)/.2)
 return z
def grid(zone):
 def rect(a,b,c,d,s):
  x,y=np.mgrid[a:b:s,c:d:s]
  return np.c_[x.ravel(),y.ravel()]
 if zone=='hood':
  v=rect(20.9,93.4,0,18,.215)
  x,y=v.T
  v=v[(y>2.2)&((x<79)|(x>88)|(y<3.5)|(y>15.45))]
  x,y=np.meshgrid(np.arange(20.9,93,.151),np.r_[np.arange(0,.8,.16),np.arange(.8,2.2,.052)])
  q=rect(79,88,3.5,15.45,.061)
  g=np.vstack([v,np.c_[x.ravel(),y.ravel()],q])
  return np.vstack([g,g[g[:,1]>0]*[1,-1]])
 v=rect(19.9,63.5,21.8,35.13,.163)
 x,y=v.T
 q=rect(26.8,42.7,24.5,32.5,.065)
 r=rect(54.2,59.4,25.9,31.1,.066)
 v=v[~(((x>26.75)&(x<42.75)&(abs(y-28.46)<4.04))|((x>54.15)&(x<59.45)&(abs(y-28.46)<2.64)))]
 v=np.vstack([v,q,r])
 v=v[abs(outline(*v.T))>.568]
 rings=[]
 for d in np.arange(-.52,.53,.048):
  l=22.32-d;R=5.62+d
  a=np.linspace(l,56,210,endpoint=False)
  b=np.linspace(-np.pi/2,np.pi/2,150)
  rings.extend([np.c_[a,a*0+R],np.c_[a,a*0-R],np.c_[56+R*np.cos(b),R*np.sin(b)],np.c_[np.full(85,l),np.linspace(-R,R,87)[1:-1]]])
 return np.vstack([v,np.vstack(rings)+[0,28.46]])*[1,zone]
def rebuild(part,zone):
 L=loops(part);assert len(L)==1
 edge=L[0];B=edge[:,:2]*[-1,1]
 poly=sh.Polygon(B);assert poly.is_valid
 sh.prepare(poly)
 g=grid(zone);g=g[sh.contains_xy(poly,*g.T)]
 dist=sh.distance(sh.points(g),poly.boundary)
 valid=dist>.061
 g=g[valid];dist=dist[valid]
 x,y=g.T;u=abs(y)
 if zone=='hood':
  z=hood(x,u)
  w=step(dist/1.07)
  w*=1-step((x-89.55)/2.52)*step((x-.006*u*u-89.55)/2.75)
 else:
  z=panel(x,u)
  # Match the fixed panel boundary without carrying the old groove through the new reveal.
  d=outline(x,u)
  j=d>-.86
  delta=edge[:,2]-deck(B[:,0],abs(B[:,1]))
  near,ix=cKDTree(B).query(g[j],k=10)
  z[j]+=np.average(delta[ix],axis=1,weights=1/(.02+near**2)**1.5)*step((d[j]+.86)/1.06)
  w=step(dist/.26)*step((x-20.76)/.56)
 old=original(part)
 j=np.flatnonzero(w<1)
 o=np.array([old(x[k],y[k]) for k in j])
 print(zone,'border deviation',np.percentile(abs(z[j]-o),[50,95,99,100]))
 z[j]+=(o-z[j])*(1-w[j])
 P=np.vstack([B,g]);V=np.vstack([edge,np.c_[-x,y,z]])
 ix=np.arange(len(B));T=triangle.triangulate(dict(vertices=P,segments=np.c_[ix,np.roll(ix,1)]),'pQY')
 assert len(P)==len(T['vertices'])
 return V[T['triangles'][:,[0,2,1]]]
if __name__=='__main__':
 raw=records(src);p=pts(raw);keep=np.ones(len(p),bool);add=[]
 for zone in ['hood',1,-1]:
  m=select(p,zone);assert keep[m].all()
  add.append(rebuild(p[m],zone));keep[m]=False
 a=np.vstack(add)
 seg=t.Trimesh(a.reshape(-1,3),np.arange(a.size//3).reshape(-1,3),process=False)
 Path('out/V161-shell.stl').write_bytes(bytes(80)+struct.pack('<I',keep.sum()+len(a))+raw[keep].tobytes()+seg.export(file_type='stl')[84:])
 print('unchanged',keep.sum(),'new faces',len(a))
