from records import *
import trimesh as t,hashlib,struct
from scipy.interpolate import CubicSpline as CS
from scipy.spatial import cKDTree,Delaunay
import shapely as sh
src=Path('out/V157-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='af89d0926b9ed9265719cf2eee487b960086906fc21358973fc91f126e949fae'
def step(u):
 u=np.clip(u,0,1)
 return u*u*(3-2*u)
import vtk,triangle
def project(x,y,z):
 return np.stack([y,z+.32*(-x-109.95)*step((4.4-z)/3)],-1)
def mask(x,y,z):
 r=np.hypot(y,z-17.9)
 return ((z<.09)&(x> -102)&(y<18.56)&(x< -89.3-2.2*step((y-13.8)/2.6)))| (y<17.86)&(r>12.35)&(r<16.33+.84*np.maximum(26-z,0))&(z<32.57)&(x< -88.7)&(x< -91.1-6*step((y-14)/3)+.78*np.maximum(z-20,0))&(x> -111.0+.59*np.maximum(z-5,0))&(x> -102.1-.13*z+16*step((z-14)/24)-15*step((17.75-y)/2.2))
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
  if len(b):print(len(b),b.min(0).round(2),b.max(0).round(2),sh.is_valid_reason(sh.Polygon(project(*b.T))) if len(b)>2 else '-')
 print(len(e),len(np.unique(e)),len(L))
 return sorted(L,key=len,reverse=True)
A=[0,20,45,70,90,110,135,150,180]
def curve(values):return CS(A,values,bc_type='clamped')
inner=curve([12.14,12.23,12.53,12.96,13.07,12.82,12.46,12.67,13.31])
lip=curve([13.72,13.93,14.53,15.10,15.17,14.90,14.63,14.99,15.79])
front=curve([92.16,92.38,93.48,95.31,97.49,100.44,104.04,106.48,109.63])
rise=curve([.08,.1,.18,.29,.33,.44,.68,.76,.40])
def shape(y,z):
 r=np.hypot(y,z-17.9);a=np.degrees(np.arctan2(y,z-17.9))
 d=r-lip(a)
 f=front(a);h=rise(a)
 # The rim flows into the hood above, and rolls back into the two side channels below.
 crown=f+h+.13
 span=step((a-76)/19)
 lower=step((a-92)/50)
 # Settle into the measured inboard fender surface without a second ridge.
 side=CS([0,2,4,6,8,10,12,14,16,18,20,22,24,26,28],[100.94,101.27,101.40,101.37,100.96,100.45,99.98,99.28,98.33,97.20,96.18,94.94,92.9,90.0,81.7])(np.minimum(z,26))
 base=95.42+.03*z-.025*np.maximum(z-12,0)**2
 back=base+(side-base)*step((y-12.80)/5.15)
 back=np.minimum(crown-.28,back)
 # Broader bottom section where the lip rolls into the keel.
 keel=step((a-139)/41)
 width=.76+.65*lower+2.25*keel
 dist=np.maximum(0,d+.23)
 roundoff=np.sqrt(dist*dist+.015)-.12247448714
 channel=back+(crown-back)*np.exp(-np.maximum(0,roundoff)/width)
 upper=crown-(.68+.27*step((a-59)/20))*roundoff
 depth=upper*(1-span)+channel*span
 # Keep a short outer wall below the rim before rolling onto the base.
 wall=CS([0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19],
 [109.89,109.83,109.65,109.32,108.88,108.22,107.12,105.18,102.64,100.0,97.82,96.35,95.66,95.72,96.62,98.49,100.35,100.85,100.93,101.],bc_type='clamped')(y)+.052*z
 diff=wall-depth
 depth+=step((d+.23)/.48)*step((5.6-z)/2.6)*np.where(diff<-.65,0,np.where(diff>.65,diff,(diff+.65)**2/2.60))
 fraction=np.clip((r-inner(a)-.06)/(lip(a)-inner(a)-.29),0,1)
 face=f+(h+.13)*fraction+.07*np.sin(np.pi*fraction)
 return np.where(d<-.23,face,depth)
def make(edge,hole,orig):
 E=project(*edge.T);I=project(*hole.T)
 poly=sh.Polygon(E,[I]);assert poly.is_valid
 sh.prepare(poly)
 # Regular points across the valley and contour-following rings along the outer lip.
 y,u=np.mgrid[0:18.6:.073,-6.65:32.6:.071].reshape(2,-1)
 z0=np.maximum(0,u)
 angle=np.degrees(np.arctan2(y,z0-17.9))
 D=np.hypot(y,z0-17.9)-lip(angle)
 q=(abs(D+.23)>.51)|(u<1.4)
 grid=np.c_[y[q],u[q]]
 ang=np.linspace(0,np.pi,721)
 rr=lip(np.degrees(ang))[None,:]+np.arange(-.715,.276,.033)[:,None]
 gy=rr*np.sin(ang);gy[:,[0,-1]]=0
 gz=17.9+rr*np.cos(ang)
 grid=np.vstack([grid,np.c_[gy.ravel(),gz.ravel()]])
 b=np.vstack([edge,hole]);B=np.vstack([E,I])
 grid=grid[sh.contains_xy(poly,*grid.T)]
 near=cKDTree(B).query(grid)[0]
 outerD=sh.distance(sh.points(grid),sh.LineString(np.vstack([E,E[:1]])))
 keep=(near>.055)&(outerD>np.where(grid[:,1]>25,.15,.117))
 grid=grid[keep];outerD=outerD[keep]
 y,u=grid.T
 # Solve the slanted projection on the bottom strip, including a tangent foot.
 z=u.copy()
 low=u<4.4
 l=y[low];q=u[low];lo=np.zeros_like(q);hi=lo+4.4
 for _ in range(19):
  zz=(lo+hi)/2
  hh=shape(l,zz)-.46*(1-step(zz/.62))
  below=zz+.32*(hh-109.95)*step((4.4-zz)/3)<q
  lo=np.where(below,zz,lo);hi=np.where(below,hi,zz)
 z[low]=(lo+hi)/2
 dep=shape(y,z)
 dep[low]=np.minimum(dep[low],109.95+(u[low]-.022)/.32+np.maximum(0,z[low]-.022)/.32)
 foot=low&(z<.62)
 z[foot]=np.maximum(z[foot],.022)
 dep[foot]=109.95+(u[foot]-z[foot])/.32
 v=np.c_[-dep,y,z]
 deg=np.degrees(np.arctan2(y,z-17.9))
 r=np.hypot(y,z-17.9)
 w=step((r-inner(deg)-.12)/.62)*step((r-12.39)/.38)
 w*=step((17.78-y)/1.92)*step(outerD/np.where(u<0,.48,1.10))*step((32.48-z)/.72)
 w*=1-step((z-24)/3)*step((r-15.40)/1.60)
 # Match the original surface at every boundary, including the existing bellmouth.
 from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
 points=vtk.vtkPoints();uv=project(*orig.transpose(2,0,1)).reshape(-1,2)
 points.SetData(numpy_to_vtk(np.c_[uv,orig[:,:,0].ravel()],deep=1))
 faces=vtk.vtkCellArray();faces.SetCells(len(orig),numpy_to_vtkIdTypeArray(np.c_[np.full(len(orig),3),np.arange(3*len(orig)).reshape(-1,3)].ravel(),deep=1))
 surf=vtk.vtkPolyData();surf.SetPoints(points);surf.SetPolys(faces)
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(surf);loc.BuildLocator()
 for i in np.flatnonzero(w<1):
  p=vtk.vtkPoints()
  loc.IntersectWithLine([y[i],u[i],-118],[y[i],u[i],-80],1e-7,p,vtk.vtkIdList(),vtk.vtkGenericCell())
  assert p.GetNumberOfPoints(),grid[i]
  old=p.GetPoint(0)[2]
  v[i,0]+= (old-v[i,0])*(1-w[i])
 # Recover the exact height after blending.
 j=(u<4.4)&(w<1)
 lo=np.zeros(j.sum());hi=lo+4.4
 for _ in range(21):
  m=(lo+hi)/2
  below=m+.32*(-v[j,0]-109.95)*step((4.4-m)/3)<u[j]
  lo=np.where(below,m,lo);hi=np.where(below,hi,m)
 v[j,2]=(lo+hi)/2
 side=y>0
 P=np.vstack([B,grid,grid[side]*[-1,1]])
 V=np.vstack([b,v,v[side]*[1,-1,1]])
 seg=np.vstack([np.c_[s,np.roll(s,1)] for s in np.split(np.arange(len(B)),[len(E)])])
 tri=triangle.triangulate(dict(vertices=P,segments=seg,holes=[[0,17.9]]),'pQY')
 assert len(tri['vertices'])==len(V)
 return V[tri['triangles'][:,[0,2,1]]]
def run():
 raw=records(src);p=pts(raw);x,y,z=p.transpose(2,0,1)
 pick=mask(x,abs(y),z).all(1)
 L=loops(p[pick]);assert len(L)==2
 f=make(L[1],L[0],p[pick])
 seg=t.Trimesh(f.reshape(-1,3),np.arange(f.size//3).reshape(-1,3),process=False)
 data=bytes(80)+struct.pack('<I',(~pick).sum()+len(f))+raw[~pick].tobytes()+seg.export(file_type='stl')[84:]
 Path('out/V158-shell.stl').write_bytes(data)
 print('unchanged',(~pick).sum(),'new',len(f))
if __name__=='__main__':run()
