"""Run in Blender 4.3 with the V174 full assembly open, from the release ZIP directory."""
import numpy as np,zipfile,hashlib
f=zipfile.ZipFile('Batmobile-V174-Complete.zip')
buf=f.read(next(n for n in f.namelist() if n.endswith('Body shell.stl')))
assert hashlib.sha256(buf).hexdigest()=='8cd00918bb72cecac510cd1e8ef6199b69ff897d55506fccd24ab5c7eb5b1954'
p=np.frombuffer(buf,np.uint8,offset=84).reshape(-1,50)[:,12:48].copy().view('<f4').reshape(-1,3,3)
p=p[(p[:,:,0].max(1)>54)&(p[:,:,0].min(1)<79)&(p[:,:,2].min(1)<23)].astype(float)-[66.88,0,10.125]
# Clip each triangle to the axial interval before projecting onto the XZ plane.
def clip(t,k,a,s):
 good=(t[:,:,k]-a)*s>=0
 n=good.sum(1);pieces=[t[n==3]]
 for count in (1,2):
  u=t[n==count]
  if not len(u):continue
  idx=(good[n==count]==(count==1)).argmax(1)
  v,w,x=[u[np.arange(len(u)),(idx+j)%3] for j in range(3)]
  def cross(y):return v+(y-v)*((a-v[:,k])/(y[:,k]-v[:,k]))[:,None]
  l,r=cross(w),cross(x)
  if count==1:pieces.append(np.stack([v,l,r],1))
  else:pieces.extend([np.stack([l,w,x],1),np.stack([l,x,r],1)])
 return np.vstack(pieces)
def distance(t,a,b,s,drop=False):
 t=clip(clip(t,1,a*s,s),1,b*s,-s)
 if not len(t):return 999
 if drop:
  h=clip(t,2,0,-1)
  if len(h) and ((h[:,:,0].min(1)<=0)&(h[:,:,0].max(1)>=0)).any():return 0
  t=t.copy();t[:,:,2]=np.maximum(t[:,:,2],0)
 u=t[:,:,[0,2]];d=np.roll(u,1,axis=1)-u
 cr=u[:,:,0]*d[:,:,1]-u[:,:,1]*d[:,:,0]
 if ((cr.min(1)>0)|(cr.max(1)<0)).any():return 0
 k=np.clip(-(u*d).sum(2)/((d*d).sum(2)+1e-30),0,1)
 return round(float(np.linalg.norm(u+k[:,:,None]*d,axis=2).min()),5)
for s in [-1,1]:
 for a,b,r in [(12.72,30.75,3),(12.95,15.95,5),(16.25,18.93,6.39),(16.4,19.15,5.36),(15.05,19.35,6.38),(12.4,14.82,9.20)]:
  for v in (False,True):
   gap=distance(p,a,b,s,v)-r
   print(s,a,b,r,'drop' if v else 'fixed',round(gap,4))
   assert gap>0
 # Static blocks and their drop paths.
 for x,X,y,Y,Z in [(-6.48,6.48,12.40,14.82,6.5),(-9.1,9.1,9.22,14.45,6.0)]:
  t=clip(clip(clip(clip(p,1,y*s,s),1,Y*s,-s),0,x,1),0,X,-1)
  print('roof',t[:,:,2].min()-Z if len(t) else 'open')
  assert not len(t) or t[:,:,2].min()>Z
