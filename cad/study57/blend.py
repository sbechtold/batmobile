import numpy as np,sys
from scipy import sparse
from scipy.sparse.linalg import spsolve
from pathlib import Path
p=Path(sys.argv[1])
d=np.load(p/'patch.npz')
v,w,ed,a=[d[k] for k in ('v','w','ed','src')]
x,y,z=a.T
def ease(u):
 t=np.clip(u,0,1)
 return t*t*(3-2*t)
wt=w*ease((x-82)/17)*ease((41-z)/11)
i,j=ed.T
# Implicit fairing with a reduced mass at the dense trailing edge.
for step in range(3):
 length=np.linalg.norm(v[i]-v[j],axis=1).clip(.025,2)
 g=sparse.coo_matrix((1/length,(i,j)),shape=(len(v),)*2).tocsr()
 g=g+g.T
 m=sparse.coo_matrix((length,(i,j)),shape=g.shape).tocsr()
 mass=np.asarray((m+m.T).sum(1)).ravel().clip(.05)
 L=sparse.diags(np.asarray(g.sum(1)).ravel())-g
 A=sparse.eye(len(v))+sparse.diags(5*wt/mass)@L
 ids=np.flatnonzero(wt>.00001)
 v[ids]+=spsolve(A[ids][:,ids],-(A@v-v)[ids])
# Draw the blunt lower trailing corner into the haunch.
X,Y,Z=v.copy().T
fade=ease((X-92)/18)*ease((abs(Y)-26)/5)*ease((43-abs(Y))/2)*ease((Z-19)/6)*ease((45-Z)/10)
v[:,0]-=fade*(3.8*np.exp(-((Z-30)/7.25)**2))
# savep/'fair.npy',v)
# Fair the join in surface units, accounting for unequal triangle sizes.
t=d['tri']
f=ease((x-81)/16)*ease((abs(y)-24)/6)*ease((43-abs(y))/4)*ease((z-19)/3)*ease((44-z)/10)*ease((x+1.5*z-119)/9)*ease((np.hypot(x-66.875,z-15.125)-19)/4)
t=t[f[t].max(1)>0]
i,j,k=np.concatenate([np.roll(t,l,axis=1) for l in range(3)]).T
ids=np.flatnonzero(f>.00001)
for _ in range(3):
 a1,b1=v[i]-v[k],v[j]-v[k]
 area=np.linalg.norm(np.cross(a1,b1),axis=1).clip(1e-9)
 mass=np.bincount(k,area,minlength=len(v)).clip(1e-7)/6
 cot=(a1*b1).sum(1)/area
 g=sparse.coo_matrix((cot/2,(i,j)),shape=(len(v),)*2).tocsr()
 g=g+g.T
 L=sparse.diags(np.asarray(g.sum(1)).ravel())-g
 A=sparse.eye(len(v))+sparse.diags(1.55*f/mass)@L
 v[ids]+=spsolve(A[ids][:,ids],-(A@v-v)[ids])
np.save(p/'fair.npy',v)
