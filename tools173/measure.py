from build import *
a,b=records(src),records('out/V173-shell.stl')
sel=np.flatnonzero((a!=b).any(1))
v,idx=np.unique(pts(a[sel]).reshape(-1,3),axis=0,return_inverse=True)
f=idx.reshape(-1,3)
edges=np.sort(np.stack([f,np.roll(f,1,1)],2).reshape(-1,2),axis=1)
sort=np.lexsort(edges.T);k=np.flatnonzero((np.diff(edges[sort],axis=0)==0).all(1))
l,r=sort[k]//3,sort[k+1]//3
x,y,z=v[edges[sort[k]]].mean(1).T
for name,arr in [('V172',a),('V173',b)]:
 p=pts(arr[sel]).astype(float)
 u=normal(p);u/=np.linalg.norm(u,axis=1)[:,None]
 angles=np.degrees(np.arccos(np.clip(np.sum(u[l]*u[r],axis=1),-1,1)))
 for side in (-1,1):
  for label,zone in [('hood',z>26),('inner wing',z<=26)]:
   m=(y*side>0)&zone
   print(name,side,label,len(angles[m]),'shared edge angles, RMS, p95, p99 and max in degrees',round(np.mean(angles[m]**2)**.5,4),np.round(np.percentile(angles[m],[95,99,100]),4))
print('Max displacement mm',np.linalg.norm(pts(a[sel])-pts(b[sel]),axis=2).max())
