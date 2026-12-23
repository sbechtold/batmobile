from records import *
from scipy.interpolate import CubicSpline as CS
from scipy.spatial import cKDTree
import trimesh as t, struct
src='out/V164-shell.stl'
def step(a):
 u=np.clip(a,0,1)
 return u*u*(3-2*u)
def reshape(p):
 x,y,z=p.transpose(2,0,1)
 pick=((x<-85)&(abs(y)<16.5)&(z>16)&(np.hypot(y,z-17.9)>11.75)).any(1)
 v=p[pick].astype(float)
 x,y,z=v.transpose(2,0,1)
 u=abs(y);a=-x;r=np.hypot(y,z-17.9)
 angle=np.degrees(np.arctan2(u,z-17.9)).clip(0,90)
 def stations(values):return CS(np.arange(0,91,10),values,bc_type='clamped')(angle)
 # Cross sections along rays from the rotor axis. Define the two faces
 # in oblique coordinates, holding a - 0.7*r constant.
 A=stations([92.48,92.54,92.74,93.08,93.59,94.2,94.82,95.48,96.45,97.7])
 R=stations([14.91,14.98,15.25,15.68,16.00,16.02,15.76,15.7,15.4,15.1])
 t0=a-A-.7*(r-R)
 outer=R-stations([.045,.045,.05,.069,.119,.208,.29,.3,.3,.3])*t0
 face=R-t0/(.7-stations([.105,.108,.12,.139,.16,.18,.20,.22,.22,.2]))
 target=(outer+face-np.hypot(outer-face,.205))*.5
 d=(.8*a-.6*z-50.78-.018*u**2-.000084*u**4)/np.sqrt(1+(.036*u+.000336*u**3)**2)
 mask=step((a-85)/1.85)*step((16.43-u)/.92)*step((r-12.55)/.86)*step((z-16)/2.5)
 blend=step((d-.38)/.50)*step((1.47-t0)/.83)*step((68-angle)/35)*step((r+.7*a-R-.7*A+2.38-.55*np.minimum(t0,0))/.97)
 dr=(target-r)*blend
 # Step from the recessed joint onto the cap.
 raised=.158*step((d-.08)/.38)*step((3.68-d)/2.75)
 cut=.075*step((.35-abs(d))/.20)
 dr+=(raised-cut)*step((16.13-u)/1.56)*step((r+.7*a-75.4)/1.5)*(1-blend)
 dr*=mask
 x-=.7*dr
 scale=dr/np.maximum(r,1)
 y+=y*scale
 z+=(z-17.9)*scale
 q=p.copy();q[pick]=v
 return q
if __name__=='__main__':
 raw=records(src);p=pts(raw);q=reshape(p)
 changed=(p!=q).any((1,2))
 print(changed.sum(),np.max(abs(p-q),axis=(0,1)))
 seg=t.Trimesh(q[changed].reshape(-1,3),np.arange(3*changed.sum()).reshape(-1,3),process=False)
 Path('out/V165-shell.stl').write_bytes(bytes(80)+struct.pack('<I',len(raw))+raw[~changed].tobytes()+seg.export(file_type='stl')[84:])
