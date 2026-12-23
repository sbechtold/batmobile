from records import *
from scipy.interpolate import CubicSpline as CS
from scipy.spatial import cKDTree
import trimesh as t, struct
src='out/V168-shell.stl'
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
 # Replace the old hood groove by extending the neighboring sheet.
 dh=(surface-h)*joint*step((2.67-b)/1.07)
 a=a+.6*dh
 Z=z+.8*dh
 r=np.hypot(u,Z-17.9)
 th=np.degrees(np.arctan2(u,Z-17.9))
 # The traced arch sits at the leading break. Use an oblique coordinate
 # through the rolled section to turn the groove down at each side.
 k=a-.65*r
 center=84.04+.00030*th**2
 seam=step((.53-abs(k-center))/.42)*step((r-13.0)/1.24)*step((89-th)/19)*step((16.64-u)/1.05)*step((a-91)/1.6)
 groove=-.29*seam
 a=a+.65*groove
 U=u+groove*u/np.maximum(r,1)
 Z=Z+groove*(Z-17.9)/np.maximum(r,1)
 # At the side the lip runs forward from the hood toward the lamp tips.
 # Keep the cap flush with the hood and the rotor seat stationary.
 body=step((16.56-u)/1.07)*step((r-11.94)/2.1)
 crown=step((a-87.7)/6.4)*body*step((Z-18)/12)
 nose=step((a-92.7)/14.0)*step((16.48-u)/1.75)*step((r-11.38)/.75)
 advance=4.37*nose
 # The inner outline is circular higher up, with a shallow rounded
 # toe below the throat, leaving a visible band of material beneath.
 lift=1.40*step((a-96)/10)*step((Z-.12)/2.0)*step((10-Z)/6.8)*step((15.8-u)/4)
 broad=step((a-87.5)/8.1)*step((r-12.03)/2.55)*step((18.67-u)/3.2)*step((Z-3)/12)*step((33-Z)/6)
 spread=1.06*broad*step(u/13)*step((108.0-a)/6)
 # Keep the belly broadly rounded below the opening. The raised
 # inside edge rolls into the lower face without lifting the floor.
 bottom=step((a-95)/8)*step((16.38-u)/2.1)*step((13-Z)/9)
 extra=bottom*(.61*np.sin(np.pi*u/15.8))*step((10-Z)/8)
 spread+=extra
 lift*=.12+.88*step((17.6-r)/3.0)
 inset=.19*np.maximum(r-11.7,0)*step((a-92.4)/2.8)*step((15.98-r)/2.24)*step((16.4-u)/1.7)
 U-=inset*u/np.maximum(r,1)
 Z-=inset*(Z-17.9)/np.maximum(r,1)
 x[:]=-a-advance+.84*crown
 y[:]=np.sign(y)*(U+spread)
 z[:]=Z+lift
 q=p.copy();q[pick]=v[idx.ravel()].reshape(-1,3,3)
 return q
if __name__=='__main__':
 raw=records(src);p=pts(raw);q=reshape(p)
 changed=(p!=q).any((1,2))
 print(changed.sum(),np.max(abs(p-q),axis=(0,1)))
 seg=t.Trimesh(q[changed].reshape(-1,3),np.arange(3*changed.sum()).reshape(-1,3),process=False)
 Path('out/V169-shell.stl').write_bytes(bytes(80)+struct.pack('<I',len(raw))+raw[~changed].tobytes()+seg.export(file_type='stl')[84:])
