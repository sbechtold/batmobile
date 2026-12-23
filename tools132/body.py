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
from scipy.interpolate import RectBivariateSpline
src=Path('out/V131-shell.stl')
assert hashlib.sha256(src.read_bytes()).hexdigest()=='20ded16c7881c153c522ce4390bd563400bbe904515811add1eb753254ab05ea'
def shape(v):
 x,Y,z=v.T.copy()
 y=abs(Y)
 # Undo the V131 bell mouth, retaining the inner ellipse.
 u=x-66.875
 h=np.maximum(0,z-11.4)
 r=np.hypot(u,h)
 dr=np.interp(y,[44.35,45.45,46.2,47.1,48.6],[0,.08,.33,.92,2.34])
 d=.973*dr*step((23.6-r)/4.9)
 scale=1-d/np.maximum(1,r)
 nx=x-u*(1-scale)
 nz=z-h*(1-scale)
 # Keep the nearly vertical trailing edge affine within each depth station.
 f=step((u-12)/3)*step((20-z)/4)
 nx+=f*(x-d-nx)
 nz+=f*(z-nz)
 # Diagonal sections indexed by Y-Z, with longitudinal interpolation.
 w=y-z
 t=(y+z)*.5
 S=RectBivariateSpline([27,32,36,40,45,51,58,65,70,76,82,88],[4,7,10,13,16,19,22,25,28],[
 [31,30,28.8,28.4,29.3,30.1,28.9,27.5,26],
 [31.3,30.4,30.2,30.4,31,31.6,31.9,31.6,30],
 [31.7,31.4,31.8,32.3,32.9,33.3,33.45,32.95,32.3],
 [32.2,32.8,33.5,34.1,34.55,34.85,34.8,34.1,33],
 [33.4,34.3,35.1,35.9,36.35,36.4,35.95,35.0,33.7],
 [35.1,36,36.95,37.74,38.05,37.65,36.75,35.6,34.2],
 [36.55,37.42,38.35,39.05,39.1,38.5,37.4,36,34.5],
 [37.25,37.95,38.83,39.48,39.57,38.87,37.5,36,34.5],
 [37.7,38,38.67,39.18,39.32,38.85,37.5,36,34.5],
 [38,37.78,38,38.28,38.53,38.25,37.45,36,34.5],
 [38.4,37.5,37.3,37.2,37.1,37,36.6,35.1,34],
 [39,37.6,37.3,36.8,36.25,35.7,35,34,33]])
 cap=np.interp(x,[29,46,57,69,77,83,89],[29,33,35,35.65,33.6,30.4,27])
 mask=step((x-28)/7)*step((88-x)/6)*step((cap-z)/2.4)*step((z-17.8)/3.5)*step((y-34.6)/2.8)*step((w-3)/5)*step((28-w)/5)
 diff=S.ev(x,w)-t
 move=mask*diff*step((3.5-abs(diff))/1.7)*step((r-dr-16.85)/2.2)
 lift=1.6*np.exp(-((x-35)/7.6)**2)*step((z-17.8)/4)*step((y-34.6)/3)*step((48-y)/4)*step((x-27)/5)*step((55-x)/7)*step((cap-z)/3)
 # Carry the rising shoulder across the shallow trough inboard of the grille.
 crown=CubicSpline([24,27,30,34,38,42,46,50,54],[21.2,21.9,23.55,26.1,28.5,30.2,31.4,32.3,33.2])(x)
 target=crown-.19*(y-38)+.065*np.maximum(37-y,0)**2
 inner=step((y-32.95)/1.07)*step((41-y)/3)*step((x-26)/6)*step((52-x)/8)*step((z-18)/4)*step((cap-z)/3)
 delta=target-nz-move-lift
 soft=.5*(delta+np.sqrt(delta**2+1.3))
 lift+=inner*(delta+(soft-delta)*step((36.4-y)/2.2))
 return np.c_[nx,Y+np.sign(Y)*move,nz+move+lift]
if __name__=='__main__':
 m=t.load(src)
 m.vertices=shape(np.asarray(m.vertices))
 m.export('out/V132-shell.stl')
