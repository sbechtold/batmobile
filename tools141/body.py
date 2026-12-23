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
# V139 shoulder and side stations, faired longitudinally. Separate cubic
# sections share one boundary but keep different tangents along the break.
edge=CubicSpline(xs,[46.72,46.67,46.54,46.44,46.53,46.725,46.955,47.16,47.30,47.37,47.34,47.24,47.065,46.815,46.595,46.43,46.29,46.105,45.91,45.76])
from scipy.interpolate import RectBivariateSpline
def net(s,rows):
 return RectBivariateSpline(xs,s,np.column_stack(rows))
top=net([-3,-2,-1,0],[
 [45.1,44.76,44.37,44.16,44.16,44.36,44.70,45.04,45.27,45.37,45.42,45.41,45.37,45.24,45.08,45.01,45.09,45.05,44.94,44.84],
 [45.58,45.3,45.07,44.95,45.03,45.27,45.65,45.89,46.03,46.11,46.07,45.96,45.84,45.75,45.65,45.57,45.54,45.43,45.23,45.16],
 [46.12,45.95,45.81,45.74,45.86,46.07,46.32,46.51,46.64,46.71,46.67,46.57,46.40,46.21,46.07,46.00,45.94,45.76,45.57,45.48],
 edge(xs)])
side=net([0,1,2,3], [edge(xs),
 [46.79,46.84,46.68,46.59,46.68,46.94,47.25,47.48,47.65,47.72,47.71,47.59,47.41,47.13,46.87,46.61,46.37,46.15,45.96,45.85],
 [46.85,46.92,46.80,46.72,46.85,47.16,47.48,47.69,47.85,47.95,47.93,47.84,47.65,47.37,47.04,46.78,46.48,46.21,46.04,46.01],
 [46.91,47.02,46.92,46.84,47,47.29,47.59,47.85,48.01,48.12,48.14,48.08,47.93,47.65,47.24,46.91,46.56,46.32,46.16,46.17]])
def field(v,k=0):
 x,y,z=v.T
 d=y-z-line(x)
 r=np.hypot(x-66.875,np.maximum(0,z-11.4)*16.58/16.8)
 w=step((x-37.4)/4)*step((96.95-x)/5.95)*step((y-43.45)/1.7)*step((z-15)/3)*step((35.2-z)/1.35)*step((r-17.48)/1.35)
 w*=step((3-abs(d))/1.6)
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
 target=np.where(a<0,top.ev(x,a),side.ev(x,a))
 shift=(target-y)*w[i]
 v[i,1:]+=shift[:,None]
 print('Range',min(shift),max(shift))
 t.Trimesh(v,f,process=False).export('out/V141-shell.stl')
