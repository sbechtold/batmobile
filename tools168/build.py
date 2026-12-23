from records import *
from scipy.interpolate import CubicSpline as CS
from scipy.spatial import cKDTree
import trimesh as t, struct
src='out/V167-shell.stl'
def step(a):
 u=np.clip(a,0,1)
 return u*u*(3-2*u)
def reshape(p):
 x,y,z=p.transpose(2,0,1)
 pick=((x<-84.8)&(abs(y)<21)&(z<34)).any(1)
 v,idx=np.unique(p[pick].reshape(-1,3),axis=0,return_inverse=True)
 v=v.astype(float)
 x,y,z=v.T
 u=abs(y);a=-x;r=np.hypot(u,z-17.9)
 s=.8*a-.6*z;h=.6*a+.8*z
 th=np.degrees(np.arctan2(u,z-17.9))
 def ring(vals):return CS([0,30,50,70,90,110,130,150,165,180],vals,bc_type='clamped')(th)
 A=ring([94.16,94.78,95.69,96.86,98.40,100.38,102.65,104.83,106.08,106.54])
 outer=ring([14.76,15.23,15.96,15.88,15.64,16.11,16.9,17.52,17.79,17.87])
 # Fit an uninterrupted flare in each axial section, from the turbine
 # seat up to the leading face. L increases through the rolled edge.
 throat=ring([11.87,11.97,12.08,12.1,12.10,12.01,11.75,11.56,11.54,11.54])
 mouth=ring([13.04,13.31,13.58,13.91,14.14,14.47,14.89,15.32,15.47,15.52])
 L=a+1.25*r
 length=A-91.5+1.25*(mouth-throat)
 t=(L-91.5-1.25*throat)/length
 flare=throat+(mouth-throat)*(.35*t+.65*t*t)
 face=mouth+(L-A-1.25*mouth)/1.30
 goal=np.maximum(flare,face)+np.maximum(.51-abs(flare-face),0)**2/2.04
 end=step((outer-.18-r)/.88)
 front=step((a-A+2.25)/1.76)
 inside=step((outer-1.12-r)/1.02)
 weight=(inside+(1-inside)*front)*end*step((a-92.28)/1.65)*step((r-11.34)/.30)*step((16.5-u)/1.25)
 weight*=step((th+3)/42)*step((z-.66)/1.35)
 dr=(goal-r)*weight*.97
 # Replace the groove and its raised edges on a surface facing the hood.
 from scipy.interpolate import RectBivariateSpline
 old=50.78+.018*u*u+.000084*u**4
 b=s-old
 rows=[0,3,6,8,10,11,12,13,14,15,16,17]
 offsets=[-2,-1,0,1,2,3,4]
 grid=[
 [77.74,78.46,79.18,79.91,80.64,81.36,82.03],
 [77.61,78.31,79.04,79.77,80.51,81.26,81.98],
 [77.39,78.10,78.82,79.54,80.29,81.02,81.68],
 [77.32,78.02,78.7,79.38,80.08,80.78,81.41],
 [77.38,78.01,78.62,79.25,79.93,80.49,80.86],
 [77.43,78.01,78.59,79.18,79.79,80.19,80.38],
 [77.5,78.08,78.6,79.1,79.59,79.78,79.93],
 [77.57,78.14,78.58,78.98,79.27,79.28,79.16],
 [77.53,78.15,78.45,78.63,78.74,78.57,78.19],
 [77.29,77.61,77.74,77.72,77.51,77.03,76.57],
 [76.15,76.01,75.69,75.36,74.34,72.13,69.14],
 [75.01,74.40,73.47,71.51,69.26,68,67]]
 surface=RectBivariateSpline(rows,offsets,grid).ev(u,b)
 d=(s-50.01-.040*u*u-.000026*u**4)/np.sqrt(1+(.080*u+.000104*u**3)**2)
 joint=step((16.32-u)/1.29)*step((b+2.18)/.96)*step((3.82-b)/1.37)*step((h-surface+1.65)/.83)*step((a-84.88-.0114*u*u)/.61)
 dh=(surface-h-.41*step((.43-abs(d))/.28)+.058*step((d-.08)/.45)*step((2.8-d)/1.5))*joint
 # Sweep the inlet back at the shoulders, keeping a rounded lower tip.
 side=step((a-92.7)/4.6)*step((16.56-u)/1.12)*step((r-11.62)/2.55)
 retreat=ring([.12,.29,.53,.98,1.43,1.58,1.38,.80,.5,.44])
 turn=side*retreat
 narrow=side*step((16.6-z)/10)*np.sin(np.pi*u/16.57)*.76
 wall=step((u-16.54)/1.67)*step((20.45-u)/2.2)*step((s-61.2)/6.3)*step((82.3-s)/4.1)*step((h-56)/4)*step((75.4-h)/4.2)*step((z-1)/5.7)*step((108.6-a)/5.2)
 x+=1.25*dr-.6*dh+turn
 y+=dr*y/np.maximum(r,1)-np.sign(y)*(narrow-.56*wall*step((74.6-s)/9.6))
 z+=dr*(z-17.9)/np.maximum(r,1)+.8*dh
 q=p.copy();q[pick]=v[idx.ravel()].reshape(-1,3,3)
 return q
if __name__=='__main__':
 raw=records(src);p=pts(raw);q=reshape(p)
 changed=(p!=q).any((1,2))
 print(changed.sum(),np.max(abs(p-q),axis=(0,1)))
 seg=t.Trimesh(q[changed].reshape(-1,3),np.arange(3*changed.sum()).reshape(-1,3),process=False)
 Path('out/V168-shell.stl').write_bytes(bytes(80)+struct.pack('<I',len(raw))+raw[~changed].tobytes()+seg.export(file_type='stl')[84:])
