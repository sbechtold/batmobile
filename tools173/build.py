from records import *
import scipy.sparse as sp
from scipy.spatial import cKDTree
import trimesh as t,hashlib
src='out/V172-shell.stl'
N=1024
base=3078593
def fixed(i):
 return (i>=base)&(i<base+338*N)&((i-base)%(169*N)<136*N)
def ramp(x):
 x=np.clip(x,0,1)
 return x*x*(3-2*x)
def zone(p):
 x,y,z=p.T
 y=abs(y);a=-x
 r=np.hypot(y,z-17.9)
 # Taper away from hood vents, outer fender crest, nose and underside.
 rear=85.25+.0114*np.minimum(y,14.9)**2+3.1*ramp((24-z)/7)
 out=18.35+2.25*ramp((24-z)/7)
 front=98.0+6.8*ramp((24-z)/12)
 return np.minimum.reduce([(a-rear)/1.5,(out-y)/1.3,(front-a)/2,(r-13.72)/.92,(z-7)/3,(21-r)/1.5])
def patch(p):
 i=np.flatnonzero(((p[:,:,0]<-83)&(p[:,:,0]>-107)&(abs(p[:,:,1])<23)&(p[:,:,2]>5)).any(1))
 v,idx=np.unique(p[i].reshape(-1,3),axis=0,return_inverse=True)
 v=v.astype(float);f=idx.reshape(-1,3)
 locked=np.zeros(len(v),bool);locked[f[fixed(i)]]=True
 w=zone(v);inside=(w>0)&~locked
 # Retain only surface regions connected to the return behind the groove.
 e=f[inside[f].all(1)]
 _,labels=sp.csgraph.connected_components(sp.coo_matrix((np.ones(e.size),(e.ravel(),np.roll(e,1,1).ravel())),shape=(len(v),len(v))),directed=False)
 active=inside&(labels==labels[np.argmin(np.linalg.norm(v-[-88,0,32.85],axis=1))])
 ring=np.zeros(len(v),bool);ring[f[active[f].any(1)]]=True
 sub=ring[f].any(1)
 ids=np.unique(f[sub]);lookup=np.zeros(len(v),int);lookup[ids]=np.arange(len(ids))
 return i[sub],v[ids],lookup[f[sub]],active[ids],(ring&~locked)[ids],w[ids]
def normal(p):
 return np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0])
def fair(v,f,active,ring,w):
 n=len(v)
 a,b,c=v[f].transpose(1,0,2)
 area=np.linalg.norm(np.cross(b-a,c-a),axis=1)
 mass=np.bincount(f.ravel(),np.repeat(area/6,3),minlength=n)
 cot=[]
 for u,z,h in [(a,b,c),(b,c,a),(c,a,b)]:
  cot.append(np.einsum('ij,ij->i',z-u,h-u)/area*.5)
 L=sp.coo_matrix((np.stack(cot,1).ravel(),(np.roll(f,-1,1).ravel(),np.roll(f,1,1).ravel())),shape=(n,n)).tocsr()
 L=L+L.T;L=sp.diags(L.sum(1).A1)-L
 B=sp.diags(1/np.sqrt(mass[ring]))@L[ring]
 A=B[:,active]
 length=.49*np.maximum(.20,ramp(w[active]))
 M=A.T@A+2.0*L[active][:,active]+sp.diags(mass[active]/length**4)
 delta=sp.linalg.spsolve(M.tocsc(),-A.T@(B@v))
 out=v.copy();out[active]+=delta
 print('vertices',len(delta),'peak displacement',np.linalg.norm(delta,axis=1).max(),flush=True)
 # Pair exact reflected samples on opposite sides.
 d,j=cKDTree(v).query(v*[1,-1,1]);pair=active&active[j]&(d<.00001)
 out[pair]=(out[pair]+out[j[pair]]*[1,-1,1])/2
 return out
if __name__=='__main__':
 assert hashlib.sha256(Path(src).read_bytes()).hexdigest()=='d7e558f27d06b6d67a7452815d7ce74de3a511c45da6ecdd0be7ec9926d6a5de'
 raw=records(src).copy();p=pts(raw)
 i,v,f,active,ring,w=patch(p)
 print('Patch',active.sum(),v[active].min(0),v[active].max(0),flush=True)
 out=fair(v,f,active,ring,w).astype('f4')
 changed=(p[i]!=out[f]).any((1,2))
 ix=i[changed];q=out[f[changed]]
 assert not fixed(ix).any()
 old=normal(p[ix].astype(float));new=normal(q.astype(float))
 ratio=(old*new).sum(1)/(old*old).sum(1)
 # Check against neighboring normals. A few original backward slivers
 # change orientation when the original fold is removed.
 e=np.sort(np.stack([f,np.roll(f,1,1)],2).reshape(-1,2),axis=1)
 j=np.lexsort(e.T);k=np.flatnonzero((np.diff(e[j],axis=0)==0).all(1))
 l,r=j[k]//3,j[k+1]//3
 u=normal(out.astype(float)[f]);u/=np.linalg.norm(u,axis=1)[:,None]
 m=changed[l]|changed[r]
 angle=np.degrees(np.arccos(np.clip((u[l]*u[r]).sum(1)[m],-1,1)))
 print("Changed orientation vs input",sum(ratio<=0),"maximum neighboring angle",angle.max())
 assert angle.max()<35
 raw[ix,12:48]=q.reshape(-1,9).view('u1')
 raw[ix,:12]=(new/np.linalg.norm(new,axis=1)[:,None]).astype('f4').view('u1')
 with open(src,'rb') as s:header=s.read(84)
 Path('out/V173-shell.stl').write_bytes(header+raw.tobytes())
