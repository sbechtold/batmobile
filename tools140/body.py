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
src=Path('out/V139-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='8b2d4a568174cd7e9083886133156e922d931a3f45ed9b1b262347b9ba3209be'
# Diagonal sections intersect both sides of the shoulder without a vertical tangent.
xs=np.arange(38,96,3)
line=CubicSpline(xs,[23.35,20.52,18.25,16.86,15.94,15.25,14.79,14.51,14.4,14.42,14.59,14.94,15.48,16.2,17.2,18.49,20.18,22.37,25.09,28.2])
edge=CubicSpline(xs,[46.8,46.78,46.68,46.61,46.68,46.93,47.26,47.57,47.77,47.85,47.81,47.64,47.39,47.11,46.89,46.73,46.57,46.38,46.14,45.8])
upper=CubicSpline([38,44,50,56,62,68,74,80,86,92,97],[.56,.69,.8,.78,.73,.73,.69,.63,.535,.455,.39])
def field(v,k=0):
 x,y,z=v.T
 d=y-z-line(x)
 r=np.hypot(x-66.875,np.maximum(0,z-11.4)*16.58/16.8)
 w=step((x-37.4)/4)*step((96.95-x)/3.95)*step((y-43.45)/1.7)*step((z-15)/3)*step((35.2-z)/1.35)*step((r-17.48)/1.35)
 w*=step((d+4.6)/2.8)*step((5.85-d)/3.85)
 return d,w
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
if __name__=='__main__':
 m=t.load(src)
 v,f=insert(np.asarray(m.vertices),np.asarray(m.faces),0)
 d,w=field(v)
 i=np.flatnonzero(w>0)
 x,y,z=v[i].T
 a=d[i]
 target=edge(x)+np.where(a<0,a*upper(x),a*(.092-.006*step((x-75)/12)-.004*a))
 shift=(target-y)*w[i]
 v[i,1:]+=shift[:,None]
 print('Range',min(shift),max(shift))
 t.Trimesh(v,f,process=False).export('out/V140-shell.stl')
