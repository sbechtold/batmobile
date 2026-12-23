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
from scipy.ndimage import gaussian_filter,map_coordinates
from scipy.interpolate import RegularGridInterpolator
base=Path('out/V154-shell.stl')
assert hashlib.sha256(base.read_bytes()).hexdigest()=='289520ed659a7e11b0918b39059d2d56116c10d3eb4fb669302e8b45b1ed77fc'
def outline(u,v):
 y=23.59+u+.155*v
 z=6.91+.037*u+.007*u*u+v*(1+.012*u)
 return np.c_[y,z]
def ring(s):
 a=4.40;b=.696;R=.77+s
 arc=np.linspace(0,np.pi/2,29)[:-1]
 u=np.r_[np.full(16,a+R),a+R*np.cos(arc),np.linspace(a,-a,120,endpoint=False),-a-R*np.sin(arc)]
 v=np.r_[np.linspace(-b,b,16,endpoint=False),b+R*np.sin(arc),np.full(120,b+R),b+R*np.cos(arc)]
 return outline(np.r_[u,-u],np.r_[v,-v])
def shape(L):
 reader=vtk.vtkSTLReader();reader.SetFileName(str(src));reader.Update()
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(reader.GetOutput());loc.BuildLocator()
 Y=np.arange(16,38.0,.065);Z=np.arange(.01,16.3,.065)
 y,z=np.meshgrid(Y,Z,indexing='ij')
 h=np.zeros_like(y)
 for k in np.ndindex(y.shape):
  p=vtk.vtkPoints()
  loc.IntersectWithLine([-118,y[k],z[k]],[-80,y[k],z[k]],1e-7,p,vtk.vtkIdList(),vtk.vtkGenericCell())
  h[k]=-p.GetPoint(0)[0] if p.GetNumberOfPoints() else 99.
 # Reconstruct the skin across the old opening between its intact upper and lower tangents.
 def H(v):return h[:,np.argmin(abs(Z-v))][:,None]
 s=np.clip((z-5.08)/(9.11-5.08),0,1)
 bridge=H(5.08)+(H(9.11)-H(5.08))*s
 skin=h+(bridge-h)*step((y-17.85)/.84)*step((30.35-y)/1.43)*((z>5.08)&(z<9.11))
 # Normalized filtering excludes the intake channel along the inner return.
 valid=(h>102.1)&(y>16.65+.143*np.maximum(z-4,0))
 filt=lambda q:gaussian_filter(q,(8.8,6.0))
 clear=filt(valid.astype(float))
 fair=filt(skin*valid)/np.maximum(.001,clear)
 surface=RegularGridInterpolator((Y,Z),fair,method='linear')
 raw=RegularGridInterpolator((Y,Z),h)
 b=L[0];E=b[:,1:]
 poly=sh.Polygon(E);assert poly.is_valid
 sh.prepare(poly)
 outer=sh.Polygon(ring(.39));inner=sh.Polygon(ring(-.59))
 grid=np.c_[y.ravel(),z.ravel()]
 grid=grid[sh.contains_xy(poly,*grid.T)&~sh.contains_xy(outer,*grid.T)]
 grid=grid[(cKDTree(E).query(grid)[0]>.065)&(sh.distance(sh.points(grid),outer)>.046)]
 # Aligned concentric paths keep triangles parallel to the curved reveal.
 paths=np.linspace(-.59,.39,35)
 offsets=CS([-.59,-.51,-.4,-.315,-.26,-.205,-.155,-.046,.05,.145,.24,.39],
 [.68,.684,.727,.795,.827,.818,.75,.345,.125,.035,.005,0],bc_type='clamped')
 rings=np.vstack([ring(s) for s in paths])
 floor=np.c_[y.ravel(),z.ravel()]
 floor=floor[sh.contains_xy(inner,*floor.T)]
 floor=floor[sh.distance(sh.points(floor),inner.boundary)>.045]
 xy=np.vstack([grid,rings,floor])
 assert sh.contains_xy(poly,*xy.T).all()
 d=sh.distance(sh.points(grid),poly.boundary)
 u,v=grid.T
 w=step(d/1.35)*step((u-16.58-.135*np.maximum(v-4,0))/1.15)*step((37.05-u)/1.34)
 w=np.maximum(w,step((1.20-sh.distance(sh.points(grid),outer))/1.15)*step(d/.49))
 # Restore exact donor samples at seam to avoid interpolation across a silhouette.
 orig=raw(grid)
 for j in np.flatnonzero((w<1)&((d<.28)|(u<19))):
  p=vtk.vtkPoints()
  loc.IntersectWithLine([-120,u[j],v[j]],[-80,u[j],v[j]],1e-7,p,vtk.vtkIdList(),vtk.vtkGenericCell())
  orig[j]=-p.GetPoint(0)[0]
 depth=surface(xy)
 depth[:len(grid)]=orig*(1-w)+depth[:len(grid)]*w
 depth[len(grid):len(grid)+len(rings)]-=np.repeat(offsets(paths),len(ring(0)))
 depth[-len(floor):]-=.68
 idx=np.arange(len(b))
 g=triangle.triangulate(dict(vertices=np.vstack([E,xy]),segments=np.c_[idx,np.roll(idx,1)]),'pQY')
 assert len(g['vertices'])==len(b)+len(xy)
 return np.vstack([b,np.c_[-depth,xy]])[g['triangles'][:,[0,2,1]]]
def run():
 a=records(src);p=pts(a);x,y,z=p.transpose(2,0,1)
 old=masks(x,abs(y),z)[0].all(1)
 retained=old&~((abs(y)>17.26+.29*np.maximum(z-7,0)+.18*np.maximum(z-10,0))&(z>2.3)).all(1)
 region=(old&~retained)|((abs(y)>26)&(abs(y)<37.05)&(x<-103.45)&(z>4.14)&(z<13.7)).all(1)
 L=loops(p[region&(y[:,0]>0)])
 assert len(L)==1
 j=np.vstack([p[retained&(y[:,0]>0)],shape(L)])
 f=np.vstack([j,j[:,[0,2,1]]*[1,-1,1]])
 seg=t.Trimesh(f.reshape(-1,3),np.arange(f.size//3).reshape(-1,3),process=False)
 raw=records(base)
 # Match the old lamp patches by their original generator's face count and bounds.
 v=pts(raw);xx,yy,zz=v.transpose(2,0,1)
 added=np.arange(len(raw))>=1337426
 drop=added&((abs(yy)>16.49)&(abs(yy)<33.01)).all(1)
 extra=key(a[region&~old])
 both=np.isin(key(raw),extra)
 assert both.sum()==len(extra)
 keep=~(drop|both)
 data=bytes(80)+struct.pack('<I',keep.sum()+len(f))+raw[keep].tobytes()+seg.export(file_type='stl')[84:]
 Path('out/V155-shell.stl').write_bytes(data)
 print('unchanged',keep.sum(),'each side',len(j))
if __name__=='__main__':run()
