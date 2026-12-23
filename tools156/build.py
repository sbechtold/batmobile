from records import *
import hashlib,struct,triangle,trimesh as t,shapely as sh
from scipy.interpolate import CubicSpline as CS
from scipy.spatial import cKDTree
from sections import reader
src=Path('out/V155-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='884f9819c4fe37c40763c1c34a06f1b765986de4233a2ee18ab6de9c03b4bc64'
def step(u):
 u=np.clip(u,0,1)
 return u*u*(3-2*u)
def project(x,y,z):
 return np.stack([np.arctan2(y-23,-x-93)*19,z],-1)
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
def run():
 a=records(src);p=pts(a)
 x,y,z=p.transpose(2,0,1)
 ang=np.degrees(np.arctan2(abs(y)-23,-x-93))
 mask=((x< -99)&(abs(y)>16.48)&(ang> -18.45)&(ang<64)&(z>.102)&(z<4.93)&(np.hypot(x+93,abs(y)-23)>16.65)).all(1)
 L=loops(p[mask&(y[:,0]>0)])
 print('sides',mask.sum(),(mask&(y[:,0]>0)).sum())
 assert len(L)==1
 e=L[0];E=project(*e.T);poly=sh.Polygon(E)
 assert poly.is_valid
 sh.prepare(poly)
 s,z=np.meshgrid(np.arange(-6.12,21.26,.074),np.r_[np.arange(.12,2.46,.058),np.arange(2.46,3.88,.032),np.arange(3.90,4.93,.053)])
 xy=np.c_[s.ravel(),z.ravel()]
 xy=xy[sh.contains_xy(poly,*xy.T)&(cKDTree(E).query(xy)[0]>.054)]
 s,z=xy.T
 theta=s/19
 deg=np.degrees(theta)
 # Smooth plan curve along the front and around the end of the pod.
 stations=[-20,-17,-13,-8,-3,2,7,11,15,19,23,27,31,35,39,43,47,51,56,60,65]
 top=CS(stations,[18.84,19.115,19.015,18.912,18.85,18.8,18.741,18.671,18.49,18.248,18.043,17.92,17.858,17.834,17.78,17.724,17.717,17.754,17.78,17.765,17.72])(deg)
 shoulder=CS(stations,[19.52,19.995,19.89,19.798,19.734,19.657,19.581,19.495,19.332,19.123,18.92,18.772,18.676,18.604,18.496,18.364,18.229,18.135,18.10,18.115,18.085])(deg)
 # Share a single eased shoulder and blend it into the original side profile.
 side=step((deg-29)/27)
 heights=[0,.32,.65,1.,1.5,2.,2.45,2.7,2.86,2.98,3.08,3.18,3.34,3.52,3.76,4.02,4.26,4.47,4.95]
 front=CS(heights,[-1.39,-.82,-.51,-.284,-.143,-.062,-.016,-.002,0,-.012,-.045,-.121,-.343,-.631,-.85,-.967,-1,-1,-1])(z)
 flank=CS(heights,[-2.40,-1.43,-1.03,-.68,-.30,-.125,-.047,-.022,-.006,0,-.004,-.019,-.09,-.258,-.51,-.805,-.95,-.995,-1])(z)
 depth=shoulder+(shoulder-top)*(front*(1-side)+flank*side)
 d=sh.distance(sh.points(xy),poly.boundary)
 w=step((deg+17.94)/4.58)*step((62.8-deg)/9)*step((z-.18)/.98)*step((4.80-z)/.61)*step(d/.28)
 ray=reader(src)
 for i in np.flatnonzero(w<1):
  orig=ray(deg[i],z[i])
  assert orig>16
  depth[i]=orig*(1-w[i])+depth[i]*w[i]
 v=np.vstack([e,np.c_[-93-depth*np.cos(theta),23+depth*np.sin(theta),z]])
 idx=np.arange(len(E))
 g=triangle.triangulate(dict(vertices=np.vstack([E,xy]),segments=np.c_[idx,np.roll(idx,1)]),'pQY')
 assert len(g['vertices'])==len(v)
 j=v[g['triangles'][:,[0,2,1]]]
 f=np.vstack([j,j[:,[0,2,1]]*[1,-1,1]])
 seg=t.Trimesh(f.reshape(-1,3),np.arange(f.size//3).reshape(-1,3),process=False)
 data=bytes(80)+struct.pack('<I',(~mask).sum()+len(f))+a[~mask].tobytes()+seg.export(file_type='stl')[84:]
 Path('out/V156-shell.stl').write_bytes(data)
 print('unchanged',(~mask).sum(),'each side',len(j))
if __name__=='__main__':run()
