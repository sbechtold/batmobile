from records import *
from scipy.interpolate import CubicSpline as CS
from scipy.spatial import cKDTree
import trimesh as t, struct
src='out/V165-shell.stl'
def step(a):
 u=np.clip(a,0,1)
 return u*u*(3-2*u)
def fair(v,sigma):
 from scipy.ndimage import gaussian_filter,map_coordinates
 pitch=.1
 origin=np.array([-113.037,-23.,-3.047])
 # Cast parallel rays along X, keeping crossings inside the working box.
 p=pts(records(src))
 p=(p[(p[:,:,0]<-83).any(1)].astype(float)-origin)/pitch
 vol=np.zeros((386,461,291),dtype='uint8')
 for part in np.array_split(p,36):
  lo=np.maximum(np.ceil(part[:,:,1:].min(1)).astype(int),0)
  hi=np.minimum(np.floor(part[:,:,1:].max(1)).astype(int),[460,385])
  size=(hi-lo+1).clip(0)
  n=size.prod(1)
  j=np.repeat(np.arange(len(n)),n)
  k=np.arange(len(j))-(np.cumsum(n)-n)[j]
  y,z=(lo[j]+np.c_[k%size[j,0],k//size[j,0]]).T
  a,b,c=part[j].transpose(1,2,0)
  b=b-a;c=c-a
  det=b[1]*c[2]-b[2]*c[1]
  with np.errstate(divide='ignore',invalid='ignore'):
   u=((y-a[1])*c[2]-(z-a[2])*c[1])/det
   w=((z-a[2])*b[1]-(y-a[1])*b[2])/det
   x=np.ceil(a[0]+u*b[0]+w*c[0])
   m=(u>=0)&(w>=0)&(u+w<=1)&(x>=0)&(x<=290)
  np.bitwise_xor.at(vol,(z[m],y[m],x[m].astype(int)),1)
 vol=np.cumsum(vol,axis=2,dtype='uint8')%2
 vol=.5*(vol[:,230:].astype('f')+vol[:,230::-1])
 field=gaussian_filter(vol,sigma/pitch,truncate=3.5)
 q=v.copy();q[:,1]=abs(q[:,1]);q[:,1]+=origin[1]
 ijk=((q-origin)/pitch).T[::-1]
 def sample(grid):return map_coordinates(grid,ijk,order=1,mode='nearest')
 gradient=np.stack([sample(np.gradient(field,pitch,axis=i)) for i in [2,1,0]],1)
 gradient[:,1]*=np.sign(v[:,1])
 offset=(.5-sample(field))/np.maximum((gradient**2).sum(1),(.29/sigma)**2)
 return gradient*offset[:,None]
def reshape(p):
 x,y,z=p.transpose(2,0,1)
 pick=((x<-86)&(abs(y)<20.7)&(z<34)).any(1)
 v,idx=np.unique(p[pick].reshape(-1,3),axis=0,return_inverse=True)
 v=v.astype(float)
 x,y,z=v.T
 u=abs(y);a=-x;r=np.hypot(u,z-17.9)
 seam=(.8*a-.6*z-50.78-.018*u**2-.000084*u**4)/np.sqrt(1+(.036*u+.000336*u**3)**2)
 # Hold the recessed boundary, hood, underside, lights and fan.
 cap=step((a-89)/3.6)*step((r-12.02)/1.45)*step((16.42-u)/1.1)
 shoulder=step((u-13.65)/2.25)*step((20.41-u)/1.44)*step((a-90)/4)*step((108-a)/4.4)*step((z-2)/5)*step((26-z)/5)
 joint=step((seam-.39)/1.6)
 wall=shoulder*step((.8*a-.6*z-59)/5.7)*step((u-14)/1.35)
 soft=cap*joint*step((z-1.5)/3.5)
 delta=fair(v,.37)*soft[:,None]*(1-wall[:,None])
 delta+=fair(v,.78)*wall[:,None]*.91
 # A broader U in elevation, with less longitudinal flare at the floor.
 foot=step((a-92)/10)*step((17-z)/10.5)*step((16.24-u)/2.5)*step((r-11.9)/2.4)
 # Spread the lower arc without building a second pair of shoulders.
 contour=CS([0,2,4,7,10,13,16,19,22],[1.25,1.56,1.59,1.25,.91,.63,.36,.14,0],bc_type="clamped")(z.clip(0,22))
 wing=step((a-91.7)/7.9)*step((16.52-u)/1.23)*step((r-11.98)/1.66)
 delta[:,1]+=np.sign(y)*contour*wing*np.tanh(u/5.5)
 delta[:,2]-=.76*foot*step((z-.65)/2.75)*step((11-u)/7)
 delta[:,0]+=foot*(1.36-.005*u*u)
 # Bring the crown forward into a single face around the throat.
 nose=step((a-87.9)/4.5)*step((r-11.94)/1.43)*step((z-12.4)/13.9)*step((16.43-u)/2.6)
 delta[:,0]-=nose*1.89
 delta[:,1]+=np.sign(y)*nose*.21*step(u/10)
 q=p.copy();q[pick]=(v+delta)[idx.ravel()].reshape(-1,3,3)
 return q
if __name__=='__main__':
 raw=records(src);p=pts(raw);q=reshape(p)
 changed=(p!=q).any((1,2))
 print(changed.sum(),np.max(abs(p-q),axis=(0,1)))
 seg=t.Trimesh(q[changed].reshape(-1,3),np.arange(3*changed.sum()).reshape(-1,3),process=False)
 Path('out/V166-shell.stl').write_bytes(bytes(80)+struct.pack('<I',len(raw))+raw[~changed].tobytes()+seg.export(file_type='stl')[84:])
