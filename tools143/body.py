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
src=Path('out/V142-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='257fa8e68e1b9097e7a25c82b9698dca71d4778e2f3504652c2e857081b5c990'
xs=[33,36,40,45,50,55,60,65,70,75,80,85,90,95]
width=CubicSpline(xs,[47.12,47.21,47.36,47.58,47.82,48.06,48.25,48.33,48.31,48.18,47.94,47.58,47.19,46.65])
peak=CubicSpline(xs,[9,10,11.8,14.4,17.6,21,24,25.65,25.3,22.8,18.9,14.6,11.8,10])
def skin(x,z):
 h=z-peak(x)
 k=step((x-72)/14)
 return width(x)-(.00155+.00135*k)*h*h-(.0011+.0049*step((x-39)/12)+.002*k)*np.maximum(h,0)**2-(.28+.12*k)*np.exp(-z/1.24)-.6*np.exp(-z/.27)
# The original arch uses 0.27 and 1.24 mm exponential returns.
stations=[84,85,86,87,88,89,90,92,94,96,98,99,100,101,102,103,104]
base=CubicSpline(stations,[47.00,46.98,46.96,46.91,46.75,46.39,45.94,45.14,44.57,44.06,43.53,43.29,43.06,42.81,42.28,41.23,39.65])
slope=CubicSpline(stations,[.084,.084,.085,.087,.10,.125,.16,.22,.28,.32,.37,.39,.41,.43,.46,.5,.55])
def profile(x,z,rear):
 if not rear:
  a=skin(x,z)+.033
  b=.8*(x+22.93)-.058-.3*np.exp(-z/1.24)-.75*np.exp(-z/.27)
  return np.minimum(a,b)-np.maximum(0,.5-abs(a-b))**2/2-.109*step((z-1.12)/2.62)-.11*step((x-48.1)/1.2)-.99*step((36.45-x)/1.4)
 h=.032+.041*np.maximum(0,x-98)**2
 a=base(x)+slope(x)*z-.4*np.exp(-(z-h+.032)/1.24)-.6*np.exp(-(z-h+.032)/.27)
 return a-.10*step((85.6-x)/1.17)-.14*step((z-1.15)/2.95)-.31*step((x-101)/2.5)-.24*step((x-98)/3)*step((z-1)/2)
def strip(rear):
 layers=[]
 for x in (np.linspace(84.31,103.65,118) if rear else np.linspace(35.03,49.45,97)):
  h=.032+(.041*max(0,x-98)**2 if rear else 0)
  z=np.array([0,.045,.101,.16,.235,.33,.44,.58,.74,.94,1.18,1.46,1.8,2.2,2.7,3.2,3.85,4.45])+h
  y=profile(x,z,rear)
  inner=min(y)-(1.4 if rear else 1.32)
  layers.append(np.c_[np.full(len(y)+2,x),np.r_[inner,y,inner],np.r_[h,z,z[-1]]])
 n=len(layers[0]);f=[]
 for j in range(len(layers)-1):
  for i in range(n):
   a=j*n+i;b=j*n+(i+1)%n
   f.extend([[a,b,b+n],[a,b+n,a+n]])
 k=(len(layers)-1)*n
 for i in range(1,n-1):f.extend([[0,i+1,i],[k,k+i,k+i+1]])
 p=t.Trimesh(np.vstack(layers),f,process=False)
 if p.volume<0:p.invert()
 assert p.is_volume
 return solid(p)
if __name__=='__main__':
 m=t.load(src)
 g=(solid(m)+(strip(False)+strip(True))).to_mesh64()
 t.Trimesh(g.vert_properties[:,:3],g.tri_verts,process=False).export('out/V143-shell.stl')
