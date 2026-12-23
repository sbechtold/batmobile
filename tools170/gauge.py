from records import *
# Intersect radial rays directly with the triangles on both sides.
for ver in (169,170):
 p=pts(records('out/V%d-shell.stl'%ver))
 p=p[(p[:,:,0]<-91).any(1)&(abs(p[:,:,1])<19).any(1)].astype(float)
 x,y,z=p.transpose(2,0,1)
 for side in (-1,1):
  rows=[]
  for angle,limit in [(0,93),(45,93.8),(90,96.5),(110,99),(130,102),(150,105),(179,108)]:
   t=np.deg2rad(angle+.01)
   d=y*np.cos(t)-side*(z-17.9)*np.sin(t)
   r=y*side*np.sin(t)+(z-17.9)*np.cos(t)
   m=(d.min(1)<=0)&(d.max(1)>0)&(r.max(1)>11.5)
   a=-x[m];b=d[m];c=r[m]
   def section(i):
    j=(i+1)%3
    w=b[:,i]/(b[:,i]-b[:,j]+1e-30)
    return np.where((w>=0)&(w<=1),np.stack([a[:,i]+w*(a[:,j]-a[:,i]),c[:,i]+w*(c[:,j]-c[:,i])]),np.nan)
   e=np.stack([section(i) for i in range(3)])
   e=e.transpose(2,0,1);e=e[~np.isnan(e[:,:,0])].reshape(-1,2,2)
   radii=[]
   for at in [limit]:
    f=e[(e[:,:,0].min(1)<=at)&(e[:,:,0].max(1)>at)]
    w=(at-f[:,0,0])/(f[:,1,0]-f[:,0,0])
    R=np.sort(f[:,0,1]+w*(f[:,1,1]-f[:,0,1]))
    print(ver,side,angle,limit,np.round(R,4),round(R[1]-R[0],3))
