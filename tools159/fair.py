from build import *
import ctypes,subprocess,tempfile
from scipy.ndimage import gaussian_filter,map_coordinates

src=Path('out/center159.stl')
def weight(x,y,z):
 r=np.hypot(y,z-17.9)
 a=np.degrees(np.arctan2(y,z-17.9))
 d=r-lip(a)
 hood=step((z-18)/6)*step((-85.95-x)/1.85)*step((r-13.02)/1.16)
 valley=step((y-10.3)/2.2)*step((x+109.05)/4.4)*step((-x-87)/4)
 valley*=step((z-0.2)/1.3)*step((27-z)/4.5)
 valley*=step((18.6-y)/1.6)+step((y-17)/1.6)*np.maximum(step((-98-x)/2.6),step((z-11)/5))
 blend=np.maximum(hood,valley)
 blend*=np.maximum(step((z-4.01)/1.9),step((-x-94.5-5.5*step((y-14.)/2.8))/1.65))
 blend*=step((-x-87.2)/1.45)
 return blend*step((22.15-y)/2.85)*step((d+.42)/1.10)*step((r-12.55)/.78)*step((x+110)/1.2)

def split(v,f):
 for it in range(4):
  w=weight(*v.T)
  edges,inv=np.unique(np.sort(f[:,[[0,1],[1,2],[2,0]]].reshape(-1,2),axis=1),axis=0,return_inverse=True)
  e=v[edges]
  sub=(np.max(w[edges],axis=1)>.025)&(np.linalg.norm(e[:,0]-e[:,1],axis=1)>.235)
  if not sub.any():break
  m=np.full(len(edges),-1);m[sub]=len(v)+np.arange(sub.sum())
  v=np.vstack([v,e[sub].mean(1)])
  a=m[inv].reshape(-1,3)
  num=(a>=0).sum(1)
  chunks=[f[num==0]]
  for k in (1,2,3):
   F=f[num==k];M=a[num==k]
   idx=(M>=0).argmax(1) if k==1 else (M<0).argmax(1)
   idx=(idx[:,None]+np.arange(3))%3
   i,j,l=np.take_along_axis(F,idx,axis=1).T
   u,b,c=np.take_along_axis(M,idx,axis=1).T
   if k==1:chunks.extend([np.c_[i,u,l],np.c_[u,j,l]])
   if k==2:chunks.extend([np.c_[c,b,l],np.c_[i,j,b],np.c_[i,b,c]])
   if k==3:chunks.extend([np.c_[i,u,c],np.c_[j,b,u],np.c_[l,c,b],np.c_[u,b,c]])
  f=np.vstack(chunks)
 return v,f

def field():
 origin=np.array([-113.,-4.,-3.]);pitch=.08251
 n=np.ceil(np.array([31.,31.,40.])/pitch).astype(int)
 image=np.zeros(tuple(n[::-1]),dtype='f4')
 with tempfile.TemporaryDirectory() as folder:
  lib=folder+'/grid.so'
  subprocess.run(['g++','-O3','-shared','-fPIC','tools159/grid.cpp','-o',lib],check=True)
  cpp=ctypes.CDLL(lib)
  cpp.sampleGrid(ctypes.c_void_p(p.ctypes.data),len(p),ctypes.c_void_p(image.ctypes.data),*map(int,n),ctypes.c_double(pitch))
 np.cumsum(image,axis=2,out=image)
 return origin,pitch,gaussian_filter(image,.87/pitch,truncate=3.0)

raw=records(src);p=pts(raw)
x,y,z=p.transpose(2,0,1)
chosen=((x<-85.8)&(x>-110.2)&(abs(y)<23.1)&(z>0.18)&(np.hypot(y,z-17.9)>12.5)).any(1)
idx=np.flatnonzero(chosen)
chosen[idx]=np.max(weight(x[idx],abs(y[idx]),z[idx]),axis=1)>0
v,f=np.unique(p[chosen].reshape(-1,3),axis=0,return_inverse=True);f=f.reshape(-1,3)

# Apply a symmetrical mask to edge selection.
w0=weight
def weight(x,y,z):return w0(x,abs(y),z)
v,f=split(v.astype(float),f)
sign=np.sign(v[:,1]);v[:,1]=abs(v[:,1])
# Lock the seam against unchanged faces.
e=np.sort(f[:,[[0,1],[1,2],[2,0]]].reshape(-1,2),axis=1)
edges,count=np.unique(e,axis=0,return_counts=True)
w=weight(*v.T);w[edges[count==1].ravel()]=0
i=w>0
print('moving',i.sum(),'of',len(v),flush=True)
origin,pitch,img=field()
def sample(q):return map_coordinates(img,((q-origin)/pitch).T[::-1],order=1)
q=v[i]
g=np.stack([(sample(q+d)-sample(q-d))/(2*pitch) for d in np.eye(3)*pitch],axis=1)
norm=np.linalg.norm(g,axis=1)
g/=np.maximum(.01,norm)[:,None]
move=np.clip((.5-sample(q))/np.maximum(.29,norm),-.48,.48)
v[i]+=g*(move*w[i]*.97)[:,None]
v[:,1]*=sign
seg=t.Trimesh(v,f,process=False)
Path('out/V159-shell.stl').write_bytes(bytes(80)+struct.pack('<I',(~chosen).sum()+len(f))+raw[~chosen].tobytes()+seg.export(file_type='stl')[84:])
