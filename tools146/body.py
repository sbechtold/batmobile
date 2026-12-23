from pathlib import Path
import numpy as np,trimesh as t,manifold3d as md,hashlib
from scipy.interpolate import CubicSpline
M=md.Manifold
def solid(m):
 a=M(md.Mesh64(np.asarray(m.vertices),np.asarray(m.faces,dtype='uint64'),face_id=np.arange(len(m.faces),dtype="uint64")))
 assert a.status()==md.Error.NoError
 return a
def step(s):
 s=np.clip(s,0,1)
 return s**3*(10+s*(-15+6*s))
src=Path('out/V145-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='3daff93fb7d1d57343975a23224c472f822a905fbdc334e817a7fcff99151747'
# Coordinates across and normal to the shoulder in a 45 degree frame.
center=CubicSpline([22,26,30,34,38,41,43,45],[.172,.195,.226,.224,.172,.124,.129,.206])
def frame(v):
 x,y,z=v.T
 h=26.6+.255*x
 return (y-32-z+h)*.5-center(x), (y-32+z-h)*.5
def field(v,k):
 x=v[:,0]
 u,p=frame(v)
 return u-k,step((x-23.6)/5.9)*step((44.7-x)/4.3)*step((p+2.35)/.48)*step((1.48-abs(u))/.35)
def insert(v,f,k):
 # Split intersected triangles on the line of the fold and keep original boundary faces.
 d,a=field(v,k)
 cut=(d[f].min(1)<0)&(d[f].max(1)>0)&(a[f].max(1)>0)
 ff=f[cut]
 e=np.vstack([ff[:,[i,(i+1)%3]] for i in range(3)])
 e=np.unique(np.sort(e,axis=1),axis=0)
 i,j=e.T
 e=e[(d[i]*d[j]<0)&(np.maximum(a[i],a[j])>.001)]
 i,j=e.T
 t0=d[i]/(d[i]-d[j])
 keep=(t0>.022)&(t0<.978)
 e=e[keep]
 i,j=e.T
 new=v[i]+(v[j]-v[i])*t0[keep,None]
 lookup={tuple(pair):n+len(v) for n,pair in enumerate(e)}
 near=np.isin(f,e.ravel()).sum(1)>=2
 faces=[]
 for tri in f[near]:
  a,b,c=tri
  s=[lookup.get(tuple(sorted(pair))) for pair in [(a,b),(b,c),(c,a)]]
  n=sum(m is not None for m in s)
  if n==0:faces.append(tri)
  elif n==1:
   h=next(i for i,u in enumerate(s) if u is not None)
   a,b,c=np.roll(tri,-h)
   faces.extend([(a,s[h],c),(s[h],b,c)])
  else:
   assert n==2
   h=(s.index(None)+1)%3
   a,b,c=np.roll(tri,-h)
   u,r=s[h],s[(h+1)%3]
   faces.extend([(a,u,r),(u,b,r),(r,c,a)])
 return np.vstack([v,new]),np.vstack([f[~near],faces])
def form(v):
 from scipy.interpolate import RectBivariateSpline
 from scipy.ndimage import gaussian_filter
 from profile146 import section
 X=np.arange(22,46,.25);U=np.linspace(-1.5,1.5,61)
 grid=np.array([[section(x,d+center(x)) for d in U] for x in X])
 surface=RectBivariateSpline(X,U,gaussian_filter(grid,(3.4,1.3)))
 u,w=field(v,0)
 I=np.flatnonzero(w>0)
 x=v[I,0];d=u[I];p=frame(v[I])[1]
 # A compact rounded crest confined to the original bevel.
 amp=CubicSpline([22,25,28,31,35,38,41,44,46],[0,.012,.041,.152,.195,.22,.148,.036,0])(x)
 radius=CubicSpline([22,26,30,34,38,40,42,44,46],[.19,.19,.18,.19,.218,.19,.12,.12,.12])(x)
 bump=np.maximum(0,1-(np.hypot(d,radius)-radius)/(np.hypot(1.41,radius)-radius))**2
 shift=w[I]*(surface.ev(x,d)-p+amp*bump)
 print('Normal shift mm',min(shift)*2**.5,max(shift)*2**.5)
 v[I,1:]+=shift[:,None]
 return v
if __name__=='__main__':
 m=t.load(src)
 v,f=np.array(m.vertices),np.array(m.faces)
 for k in [0,-.18,.18,-.39,.39,-.69,.69]:
  v,f=insert(v,f,k)
 t.Trimesh(form(v),f,process=False).export('out/V146-shell.stl')
