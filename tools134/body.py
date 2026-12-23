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
src=Path('out/V133-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='d6fc227301132863c65887514187542d7c58cee45ebba7477439b65cac63e305'
# The two folds are defined in cross sections by |Y|-Z. They never cut into the panel.
arc=CubicSpline([26,32,36,43,50,58,65,71,77,82,87,92,98],
 [21,19.6,18.5,16.7,14.6,12.5,11.9,12.25,13.5,15.6,18.6,22.8,27])
brow=CubicSpline([25,32,36,44,52,58,64,75],[23,24,24.35,22.05,20.6,20,20,21])
def field(v,k):
 x,Y,z=v.T
 y=abs(Y)
 w=y-z
 r=np.hypot(x-66.875,z-11.4)
 taper=step((x-30)/7)*step((93-x)/9)*step((y-41.6)/2.6)*step((z-18.35)/3)*step((r-17.4)/2.1)
 if k==0:
  return w-arc(x),taper
 return w-brow(x),taper*step((60-x)/10)*step((x-30)/4)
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
 out=v.copy()
 for k in range(2):
  d,w=field(v,k)
  length=np.where(d<0,4.5,5.6) if k==0 else np.where(d<0,4.8,6.)
  s=np.maximum(0,1-abs(d)/length)
  h=w*s**2*(.6 if k==0 else .29)
  out[:,1]+=np.sign(v[:,1])*h*(1 if k==0 else 1.1)
  out[:,2]+=h*(1 if k==0 else .45)
 return out
if __name__=='__main__':
 m=t.load(src)
 v,f=np.asarray(m.vertices),np.asarray(m.faces)
 for k in range(2):v,f=insert(v,f,k)
 t.Trimesh(form(v),f,process=False).export('out/V134-shell.stl')
