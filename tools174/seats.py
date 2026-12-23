import shapely as sh
from records import *
import hashlib
axes=[(x,y*s) for x,y in [(-82.5,7.25),(21,21),(91,23)] for s in (-1,1)]
hatch=[(-27.24,s*17.85) for s in (-1,1)]
def measure(p,center,radius,low,high):
 r=np.linalg.norm(p[:,:,:2]-center,axis=2);z=p[:,:,2]
 wall=(abs(r-radius)<.00002).all(1)&(np.ptp(z,axis=1)>.001)&(z.min(1)>=low-.00002)&(z.max(1)<=high+.00002)
 q=p[wall]
 assert len(q)>=120
 # Verify both bounding circles including every polygon chord.
 result=[]
 for level in (low,high):
  v=np.unique(q[abs(q[:,:,2]-level)<.00002,:2],axis=0)-center
  assert len(v)>=60
  v=v[np.argsort(np.arctan2(v[:,1],v[:,0]))]
  w=np.roll(v,-1,axis=0)
  h=(v[:,0]*w[:,1]-w[:,0]*v[:,1])/np.linalg.norm(v-w,axis=1)
  assert h.min()>radius-.002
  result.append((len(v),2*h.min(),2*np.max(np.linalg.norm(v,axis=1))))
 assert abs(q[:,:,2].min()-low)<.00002 and abs(q[:,:,2].max()-high)<.00002
 assert result[0][0]==result[1][0]
 if low>=3.5: assert len(q)==2*result[0][0]
 # Intersect the open depth interval and check every projected face,
 # including any split triangles in a cylindrical wall.
 bound=radius
 for face in p[(z.min(1)<high-.00002)&(z.max(1)>low+.00002)]:
  for sign,level in [(1,low+.00002),(-1,high-.00002)]:
   poly=[]
   for a,b in zip(face,np.roll(face,-1,0)):
    u,v=sign*(a[2]-level),sign*(b[2]-level)
    if u>=0:poly.append(a)
    if (u>=0)!=(v>=0):poly.append(a+u/(u-v)*(b-a))
   face=np.array(poly)
  if len(face): bound=min(bound,sh.MultiPoint(face[:,:2]).convex_hull.distance(sh.Point(center)))
 assert bound>=radius-.002,(center,radius,bound)
 return result[0]
def local(p,xy):
 x,y=xy
 return p[(p[:,:,0].min(1)<x+2.2)&(p[:,:,0].max(1)>x-2.2)&(p[:,:,1].min(1)<y+2.2)&(p[:,:,1].max(1)>y-2.2)&(p[:,:,2].min(1)<10)].astype(float)
def seat(p,xy):
 q=local(p,xy)
 a=measure(q,xy,1.63,3.5,6.95)
 b=measure(q,xy,1.195,6.95,9.18)
 print('insert',xy,'pilot N/min/max diameter',a[0],round(a[1],6),round(a[2],6),'relief N/min/max diameter',b[0],round(b[1],6),round(b[2],6))
 return a[1]
chassis='out/V160-chassis.stl'
assert hashlib.sha256(Path(chassis).read_bytes()).hexdigest()=='59c8e23b6142a6f8a0ce690ba377b2b5000d05c818edaa2fa4fbb3bcc24f0cb5'
p=pts(records(chassis))
ref=[seat(p,c) for c in hatch]
for c in axes:
 q=local(p,c)
 measure(q,c,2.15,0,2.1)
 measure(q,c,1.15,2.1,3.5)
print('Six matching chassis axes, head seats 4.30 x 2.10, screw passage 2.30 through remaining 1.40')
p=pts(records('out/V174-shell.stl'))
got=[seat(p,c) for c in axes]
diff=np.max(abs(np.subtract.outer(got,ref)))
print('Max minimum-diameter difference due to polygon count mm',diff)
assert diff<.002
print('Eight pilot walls diameter 3.26 from Z3.50 to 6.95 (3.45 deep). Relief diameter 2.39 through Z9.18 (5.68 total).')
print('Nominal tip margin M2x6',round(5.68-(6-1.4),2))
