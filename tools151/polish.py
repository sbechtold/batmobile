from build import *
from scipy.sparse import csr_matrix
raw=records('out/raw151.stl')
p=pts(raw)
x,y,z=p.transpose(2,0,1)
sel=(x.min(1)>-109)&(x.max(1)<15)&(abs(y).min(1)>23)&(z.max(1)<31.1)
v,f=np.unique(p[sel].reshape(-1,3),axis=0,return_inverse=True)
v=v.astype(float)
f=f.reshape(-1,3)
x,y,z=v.T
az=abs(y)
radius=np.hypot(x+72.12,np.maximum(z-10.15,0)*15.362/15.46)
a,b,c=f.T
i,j=np.r_[a,b,c],np.r_[b,c,a]
A=csr_matrix((np.ones(len(i)),(i,j)),shape=(len(v),)*2)
def relax(w,it):
 ids=np.flatnonzero(w>0)
 B=A[ids]
 n=B.sum(1).A
 for _ in range(it):
  v[ids]+=w[ids,None]*(B@v/n-v[ids])
# Remove slivers at the tangent of the rolled return.
relax(.39*step((.49-abs(radius-15.84))/.33)*step((az-39.55)/.7)*step((z-.27)/.58),4)
# Blend the old rocker edge into the new skin.
relax(.38*step((x+56.2)/1.8)*step((-31.95-x)/2.3)*step((az-38.5)/.9)*step((3.1-abs(z-5.7-.2*(x+51)))/1.9),9)
# Fair only the foot of each front return, retaining the flat underside.
w=step((x+91.44)/1.06)*step((-87.96-x)/.49)*step((2.14-z)/.93)*step((az-40.38)/.43)
target=41.112+.027*(x+90)
y-=np.sign(y)*.915*w*np.maximum(0,abs(y)-41.15)*step(z/.23)
# The bottom plane has a tiny pre-existing notch in only one triangulation.
k=(abs(x+50.037468)<.00002)&(abs(y-26.059471)<.00002)&(z<.04)
x[k]-=.00045
p[sel]=v[f]
# Retain original binary records everywhere outside the change.
a=records('out/V150-shell.stl')
r=raw.copy();r[:,12:48]=p.reshape(-1,9).view('u1')
_,ia,ib=np.intersect1d(key(a),key(r),assume_unique=True,return_indices=True)
new=p[np.setdiff1d(np.arange(len(r)),ib)]
# Use one common pipe triangulation for both sides.
m=new[:,:,0].min(1)>-33
q=new[m&(new[:,0,1]>0)]
new=np.concatenate([new[~m],q,q[:,[0,2,1]]*[1,-1,1]])
patch=t.Trimesh(new.reshape(-1,3),np.arange(new.size//3).reshape(-1,3),process=False)
path=Path('out/V151-shell.stl')
path.write_bytes(bytes(80)+struct.pack('<I',len(ia)+len(new))+a[np.sort(ia)].tobytes()+patch.export(file_type='stl')[84:])
print(len(ia),len(new),k.sum())
