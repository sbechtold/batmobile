from records import *
# Intersect radial rays directly with the triangles on both sides.
for ver in (167,168):
 p=pts(records('out/V%d-shell.stl'%ver))
 p=p[(p[:,:,0]<-93).any(1)&(abs(p[:,:,1])<17).any(1)].astype(float)
 x,y,z=p.transpose(2,0,1)
 for side in (-1,1):
  rows=[]
  for angle,limit in [(90,97),(110,99),(130,101),(150,103),(170,104)]:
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
   for at in np.arange(94.1,limit-.5,.25):
    f=e[(e[:,:,0].min(1)<=at)&(e[:,:,0].max(1)>at)]
    w=(at-f[:,0,0])/(f[:,1,0]-f[:,0,0])
    radii.append(min(f[:,0,1]+w*(f[:,1,1]-f[:,0,1])))
   rows.extend(np.diff(radii,2))
  print(ver,side,'peak negative second difference (mm)',min(rows),'count below -0.001 mm',np.sum(np.array(rows)<-.001))
  print(ver,side,'inlet RMS second difference at 0.25 mm (mm)',np.mean(np.square(rows))**.5)
