from records import *
from scipy.interpolate import CubicSpline as CS
from scipy.spatial import cKDTree
import trimesh as t, struct, hashlib
src='out/V163-shell.stl'
def step(a):
 u=np.clip(a,0,1)
 return u*u*(3-2*u)
# Measured V163 outer break, from the lower return to the hood.
Z=[.35,.47,.83,1.38,2.12,3,3.99,5.06,6.17,7.29,8.38,9.47,10.58,11.72,12.89,14.10,15.35,16.62,17.9,19.18,20.46,21.7,22.9,24.04,25.12,26.11,27.03]
reach=CS(Z,[108.20,108,107.44,106.59,105.57,104.54,103.61,102.78,102.05,101.4,100.85,100.39,100.05,99.84,99.63,99.33,98.90,98.38,97.80,97.23,96.69,96.17,95.69,95.24,94.83,94.44,94.08])
width=CS(Z,[0,1.52,3.01,4.43,5.74,6.95,8.03,8.99,9.84,10.64,11.45,12.27,13.09,13.85,14.53,15.11,15.54,15.8,15.87,15.77,15.46,14.98,14.35,13.55,12.68,11.79,10.89])
aim=CS([.35,2,4,7,10,13,16,19,22,25,27.03],[108.2,107.56,106.52,104.77,102.89,100.98,99.13,97.4,95.98,94.87,94.08])
span=CS([1.38,2,4,7,10,13,16,18.4,21,23,25,27.03],[4.43,5.85,8.48,11.18,13.13,14.51,15.29,15.48,15.15,14.31,12.76,10.89])
def reshape(p):
 x,y,z=p.transpose(2,0,1)
 pick=((x<-93.55)&(abs(y)<16.45)&(z<25.5)&(z>.18)&(np.hypot(y,z-17.9)>9.8)).any(1)
 v=p[pick].astype(float)
 x,y,z=v.transpose(2,0,1)
 u=abs(y);a=-x
 h=z.clip(.35,27.03)
 fade=step((a-93.55)/np.clip(reach(h)-94.45,1.9,7.4))*step((16.45-u)/.64)*step((25.5-z)/3.3)*step((z-.18)/1.85)
 fade*=step((np.hypot(y,z-17.9)-9.8)/1.85)
 low=CS([0,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],[0,.015,.11,.30,.50,.89,1.31,1.65,1.92,2.17,2.28,2.14,1.8,1.35,.95,.8],bc_type="clamped")(u.clip(0,16))
 trans=step((z-6)/7)
 dx=low*(1-trans)+(aim(h)-reach(h))*.85*trans
 dy=(span(h.clip(1.38))-width(h))*step((z-1.8)/4.5)
 # Taper out over the center and at the fixed ends.
 side=step(u/np.maximum(3,width(h)-1.5))
 x-=fade*dx*(1-trans+side*trans)
 y+=np.sign(y)*fade*dy*side
 q=p.copy();q[pick]=v
 return q
if __name__=='__main__':
 raw=records(src);p=pts(raw);q=reshape(p)
 changed=(p!=q).any((1,2))
 print(changed.sum(),np.max(abs(p-q),axis=(0,1)))
 seg=t.Trimesh(q[changed].reshape(-1,3),np.arange(3*changed.sum()).reshape(-1,3),process=False)
 Path('out/V164-shell.stl').write_bytes(bytes(80)+struct.pack('<I',len(raw))+raw[~changed].tobytes()+seg.export(file_type='stl')[84:])
