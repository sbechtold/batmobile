"""Run in Blender 4.3 with the V174 full assembly open, from the release ZIP directory."""
import bpy
import numpy as np,zipfile,hashlib
f=zipfile.ZipFile('Batmobile-V174-Complete.zip')
buf=f.read(next(n for n in f.namelist() if n.endswith('Body shell.stl')))
assert hashlib.sha256(buf).hexdigest()=='8cd00918bb72cecac510cd1e8ef6199b69ff897d55506fccd24ab5c7eb5b1954'
p=np.frombuffer(buf,np.uint8,offset=84).reshape(-1,50)[:,12:48].copy().view('<f4').reshape(-1,3,3)
p=p[(p[:,:,0].max(1)>54)&(p[:,:,0].min(1)<79)&(p[:,:,2].min(1)<23)].astype(float)-[66.88,0,10.125]
def obj(name):
 o=bpy.data.objects[name]
 a=np.array([tuple(o.matrix_world @ v.co) for v in o.data.vertices])
 o.data.calc_loop_triangles()
 return a[np.array([tuple(t.vertices) for t in o.data.loop_triangles])]-[66.88,0,15.125]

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
 for a,b,r,expected,install in [(12.7,30.8,3,.31721,.29437),(13,16,5,4.804,4.804),(15.95,16.8,3.8,5.21025,5.21025),(16.4,19.2,5.5,1.118,1.118)]:
  gap=distance(p,a,b,s)-r
  drop=distance(p,a,b,s,True)-r
  print(s,a,b,'shell',round(gap,5),'drop',round(drop,5))
  assert np.allclose([gap,drop],[expected,install],atol=.001)
 for name in ['V160-chassis',f'cap-rear{s}',f'M2-caprear{s}-4.1',f'M2-caprear{s}4.1']:
  gap=distance(obj(name),13,16,s)-5
  print(name,round(gap,4))
  assert abs(gap+(1.9 if name.startswith('M2') else 3))<.001
print('V174 reference measurements reproduced')
