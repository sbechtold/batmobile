from build import *
from scipy.sparse import coo_matrix,diags
raw=records('out/smooth160.stl')
p=pts(raw);x,y,z=p.transpose(2,0,1)
keep=((x<-89)&(x>-108)&(abs(y)>14)&(abs(y)<29)&((z<2)|(z>24))).any(1)
idx=np.flatnonzero(keep)
def weight(v):
 x,y,z=v.T
 def spot(a,b,c,r):
  u=np.clip(1-((x-a)**2+(abs(y)-b)**2+(z-c)**2)/r**2,0,1)
  return u*u*(3-2*u)
 return np.maximum.reduce([spot(-105.99,18.91,.596,.30),spot(-91.96,16.04,25.98,1.52),spot(-90.95,27.775,.033,.21)])
idx=idx[weight(p[idx].reshape(-1,3)).reshape(-1,3).max(1)>0]
v,f=np.unique(p[idx].reshape(-1,3),axis=0,return_inverse=True);f=f.reshape(-1,3)
v=v.astype(float)
a,b=f.ravel(),np.roll(f,1,axis=1).ravel()
L=coo_matrix((np.ones(len(a)),(a,b)),shape=(len(v),)*2).tocsr()
L=diags(1/np.maximum(1,np.asarray(L.sum(axis=1)).ravel()))@L
w=weight(v)
for it in range(15):
 d=L@v-v
 v+=.51*d*np.minimum(w*2,1)[:,None]*np.minimum(1,.011/np.maximum(np.linalg.norm(d,axis=1),1e-6))[:,None]
out=raw.copy()
out[idx]=np.frombuffer(t.Trimesh(v,f,process=False).export(file_type='stl')[84:],dtype='u1').reshape(-1,50)
Path('out/V160-shell.stl').write_bytes(bytes(80)+struct.pack('<I',len(out))+out.tobytes())
