from records import *
import trimesh as t
path=Path('out/V154-shell.stl')
a=records(path);p=pts(a)
x,y,z=p.transpose(2,0,1)
pick=((x<-88)&(x>-95)&(abs(y)<13)&(z>4)).any(1)
v,f=np.unique(p[pick].reshape(-1,3),axis=0,return_inverse=True)
f=f.reshape(-1,3)
x,y,z=v.T
r=np.hypot(y,z-17.9)
# Ease only the cut edges where stays land, keeping the donor vertices locked.
q=(((abs(x+91.15)<.007)&(abs(r-5.66)<.02))|((abs(x+91.90846)<.0001)&(abs(y)<.70)&(z>29.7)))
src=pts(records('out/front154.stl'))
from scipy.spatial import cKDTree
q&=cKDTree(src[(src[:,:,0]<-88).any(1)].reshape(-1,3)).query(v)[0]>.000005
print(q.sum())
for j in np.flatnonzero(q):
 nbr=np.unique(f[(f==j).any(1)])
 dv=v[nbr].mean(0)-v[j]
 v[j]+=dv*min(.05,.0018/max(np.linalg.norm(dv),1e-8))
def cross(p):return np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0])
a0=cross(p[pick]);a1=cross(v[f])
# Five sub-micron slivers were folded back onto the adjacent face during STL rounding.
changed=(a0*a1).sum(1)<=0
assert np.all(np.linalg.norm(a0[changed],axis=1)<2e-7)
assert np.all(np.linalg.norm(a1[changed],axis=1)>2e-7)
p[pick]=v[f]
m=t.Trimesh(p[pick].reshape(-1,3),np.arange(p[pick].size//3).reshape(-1,3),process=False)
new=a.copy();new[pick]=np.frombuffer(m.export(file_type='stl'),dtype='u1',offset=84).reshape(-1,50)
path.write_bytes(path.read_bytes()[:84]+new.tobytes())
