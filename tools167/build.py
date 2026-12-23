from records import *
from scipy.interpolate import CubicSpline as CS
from scipy.spatial import cKDTree
import trimesh as t, struct
src='out/V166-shell.stl'
def step(a):
 u=np.clip(a,0,1)
 return u*u*(3-2*u)
def wings(s,h):
 # Width across the inner wall as a function of two tilted coordinates.
 from scipy.interpolate import RectBivariateSpline
 S=np.arange(62,83,2)
 H=[57,60,63,66,69,72,75]
 table=[
 [13,13.5,14,14.8,15.5,16.6,19.55],
 [13.5,14,14.9,15.6,16.3,17.4,19.9],
 [14,14.8,15.65,16.63,17.44,18.41,20.02],
 [15.2,15.99,16.87,17.53,18.06,18.91,20.16],
 [15.8,16.67,17.41,17.95,18.39,19.21,20.25],
 [16.46,17.29,17.90,18.27,18.67,19.44,20.29],
 [17.18,17.8,18.24,18.53,18.96,19.64,20.30],
 [17.83,18.24,18.52,18.77,19.09,19.64,20.21],
 [18.37,18.59,18.73,18.91,19.09,19.38,19.85],
 [18.78,18.91,18.98,18.93,18.85,18.82,19.11],
 [19.0,19.28,19.12,18.78,18.24,18.03,18.23]]
 return RectBivariateSpline(S,H,table).ev(s,h)
def reshape(p):
 x,y,z=p.transpose(2,0,1)
 pick=((x<-89)&(abs(y)<21)&(z<34)).any(1)
 v,idx=np.unique(p[pick].reshape(-1,3),axis=0,return_inverse=True)
 v=v.astype(float)
 x,y,z=v.T
 u=abs(y);a=-x;r=np.hypot(u,z-17.9)
 s=.8*a-.6*z;h=.6*a+.8*z
 th=np.degrees(np.arctan2(u,z-17.9))
 def ring(vals):return CS([0,30,50,70,90,110,130,150,165,180],vals,bc_type='clamped')(th)
 # A single swept section with a flared throat and narrow edge radii.
 A=ring([94.22,94.78,95.69,96.86,98.40,100.38,102.65,104.83,106.08,106.54])
 outer=ring([14.76,15.23,15.96,15.88,15.64,16.11,16.9,17.52,17.79,17.87])
 inner=ring([12.84,12.95,13.08,13.28,13.48,13.65,13.84,13.98,14.08,14.13])
 slope=ring([.40,.37,.32,.30,.305,.303,.30,.305,.306,.31])
 base=A-3.65
 middle=(inner+outer)*.5-.32
 da=a-base;dr=r-middle
 def join(a,b,w):
  return np.maximum(a,b)+np.maximum(w-abs(a-b),0)**2/(4*w)
 def dist(k):
  t=base+da*k-A
  radius=middle+dr*k
  face=t-.075*(radius-inner)+.025*(radius-inner)**2
  bore=inner+slope*t+.006*t*t-radius
  return join(join(face,bore,.79),radius-outer+.055*t,.49)
 lo=np.zeros(len(v));hi=lo+2.5
 for i in range(23):
  k=(lo+hi)*.5
  bad=dist(k)>0
  hi=np.where(bad,k,hi);lo=np.where(bad,lo,k)
 d=(s-50.78-.018*u**2-.000084*u**4)/np.sqrt(1+(.036*u+.000336*u**3)**2)
 mask=step((da+.35)/2.58)*step((r-11.98)/1.1)*step((16.52-u)/1.02)*step((z-.12)/1.14)*step((d-.47)/1.84)
 mask*=step((outer+1.0-r)/1.1)*step((a-89.9)/1.9)
 # Continue the inside flare over a longer run before it meets the lip.
 t=a-A
 flare=inner+slope*t+.006*t*t
 inside=step((middle-r)/.68)*step((-t-.32)/1.12)*step((th-71)/42)
 carry=step((t+8.5)/6.5)*step((r-11.8)/.67)*step((a-91)/3.2)
 shift=(flare-r)*inside*carry
 f=(k-1)*mask*(1-inside)*.89*(.25+.75*step((th-9)/36))
 # Refit the two recessed walls, retaining the shoulder and light boundaries.
 w=step((s-63)/4)*step((81-s)/3)*step((h-57)/3)*step((75.32-h)/2.3)*step((u-16.41)/1.05)*step((20.51-u)/.64)*step((z-1.2)/3.4)*step((108-a)/3)
 dy=(wings(s,h)-u)*w*.94
 # Preserve the local spacing of a near-degenerate fan of triangles
 # on the wall by translating the immediate neighborhood as a unit.
 distance=np.sqrt((a-102.726)**2+(z-7.772)**2+(u-18.93)**2)
 local=step((.58-distance)/.46)
 dy=dy*(1-local)+.076*local
 x-=da*f
 y+=(dr*f+shift)*y/np.maximum(r,1)+np.sign(y)*dy
 z+=(dr*f+shift)*(z-17.9)/np.maximum(r,1)
 q=p.copy();q[pick]=(v)[idx.ravel()].reshape(-1,3,3)
 return q
if __name__=='__main__':
 raw=records(src);p=pts(raw);q=reshape(p)
 changed=(p!=q).any((1,2))
 print(changed.sum(),np.max(abs(p-q),axis=(0,1)))
 seg=t.Trimesh(q[changed].reshape(-1,3),np.arange(3*changed.sum()).reshape(-1,3),process=False)
 Path('out/V167-shell.stl').write_bytes(bytes(80)+struct.pack('<I',len(raw))+raw[~changed].tobytes()+seg.export(file_type='stl')[84:])
