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
src=Path('out/V141-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='55d686d9d8a47184447ced9b9e2a63e800e6538fae377960f8b1136e477a64ae'
# Diagonal sections intersect both sides of the shoulder without a vertical tangent.
xs=np.arange(38,96,3)
line=CubicSpline(xs,[23.35,20.52,18.25,16.86,15.94,15.25,14.79,14.51,14.4,14.42,14.59,14.94,15.48,16.2,17.2,18.49,20.18,22.37,25.09,28.2])
# V139 shoulder and side stations, faired longitudinally. Separate cubic
# sections share one boundary but keep different tangents along the break.
edge=CubicSpline(xs,[46.72,46.67,46.54,46.44,46.53,46.725,46.955,47.16,47.30,47.37,47.34,47.24,47.065,46.815,46.595,46.43,46.29,46.105,45.91,45.76])
# Fit each side separately with a monotone tangent progression.
stations=np.arange(50,92,2)
inside=CubicSpline(stations,[43.30,43.35,43.50,43.73,43.98,44.17,44.32,44.41,44.49,44.51,44.53,44.59,44.60,44.52,44.44,44.37,44.43,44.56,44.69,44.74,44.72])
outside=CubicSpline(stations,[47.21,47.38,47.58,47.76,47.92,48.06,48.16,48.22,48.25,48.25,48.22,48.16,48.06,47.92,47.73,47.50,47.22,46.98,46.80,46.68,46.55])
def curve(x,d):
 e=edge(x)
 a=(e-inside(x))/4
 b=(outside(x)-e)/4.65
 # Anchor slopes at the two ends of the return.
 k=CubicSpline([50,56,64,70,74,78,82,86,90],[.07,.115,.142,.132,.089,.087,.095,.057,.01])(x)
 j=CubicSpline([50,56,62,68,74,78,82,86,90],[.034,.072,.132,.145,.135,.11,.038,.004,0])(x)
 t=-d/4
 u=d/4.65
 return np.where(d<0,e+d*(a-k+k*t*t),e+d*(b+j-j*u))
def mask(v):
 x,y,z=v.T
 d=y-z-line(x)
 r=np.hypot(x-66.875,np.maximum(z-11.4,0)*16.58/16.8)
 w=step((x-51)/7)*step((88-x)/6)*step((y-43.55)/.9)*step((34.4-z)/.38)*step((r-17.49)/.65)
 w*=step((d+4.02)/.84)*step((4.65-d)/1.05)*step((abs(d)-.025)/.19)
 return d,w
if __name__=='__main__':
 m=t.load(src)
 v=np.array(m.vertices)
 d,w=mask(v)
 i=np.flatnonzero(w>0)
 x,y,z=v[i].T
 shift=(curve(x,d[i])-y)*w[i]
 v[i,1:]+=shift[:,None]
 print('Range',min(shift),max(shift))
 t.Trimesh(v,m.faces,process=False).export('out/V142-shell.stl')
