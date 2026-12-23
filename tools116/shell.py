import sys
sys.path.insert(0,'tools107')
from build import *
from scipy.interpolate import PchipInterpolator
# Inner profiles: X, wall half-width, crown half-width, height, roof pitch.
def solid(profiles):
 p=np.array(profiles);n=len(p[0]);faces=[]
 for i in range(len(p)-1):
  for j in range(n):
   a=i*n+j;b=i*n+(j+1)%n;faces.extend([(a,b,b+n),(a,b+n,a+n)])
 k=(len(p)-1)*n
 for j in range(1,n-1):faces.extend([(0,j+1,j),(k,k+j,k+j+1)])
 q=t.Trimesh(p.reshape(-1,3),faces,process=False)
 if q.volume<0:q.invert()
 assert q.is_volume
 o=md.Manifold(md.Mesh64(np.asarray(q.vertices),np.asarray(q.faces,dtype="uint64")))
 return pair(o^box(-120,120,0,50,0,55))
def cross(x,w,yz,bottom=3.5):
 return [(x,-w,bottom),(x,w,bottom)]+[(x,y,z) for y,z in yz]+[(x,-y,z) for y,z in yz[::-1]]
def loft(rows,low=3.5):
 a=np.array(rows);f=PchipInterpolator(a[:,0],a[:,1:],axis=0);out=[]
 for x in np.unique(np.concatenate([np.linspace(i,j,int(np.ceil((j-i)/.50))+1) for i,j in zip(a[:-1,0],a[1:,0])])):
  w,r,h,k=f(x)
  out.append(cross(x,w,[(w,h-k*(w-r)),(r,h)],low))
 return solid(out)
def fill(rows,low=3.5):
 return solid([cross(x,w,[(w,z),(r,h)],low) for x,w,z,r,h in rows])
def redesign(s):
 # Front cheek behind the open axle port.
 f=fill([(-67,19.35,18,11,26.6),(-56,19.42,25.6,15,26.55),(-54.6,22.1,25.9,21.5,26.0),(-51,28.37,19.4,22,25.6),(-46,34.3,12.2,22,25)])
 front=loft([(-67,19,10,26,10/9),(-65,19,10.4,26,1.09),(-61,19,12.5,25.8,1.06),(-56,19.12,16,25.15,1.04),(-53,23.6,19.2,24.45,1.04),(-51,27.95,20.56,24.19,1.04),(-46,33.99,21.298,24.068,1.04)])
 # Cockpit above battery, terminals and front motor bridge.
 c=fill([(-15,29.8,17,21.6,24.75),(-10,29.35,17.6,21.6,25),(-6,28.8,18.8,17,29.55),(-3,28.4,19.2,15,32.2),(0,28.4,22.9,14,33.7),(4.95,28.4,22.9,13.5,36.8),(10,28.4,22.5,13.5,37.6),(16.98,28.22,25,13.5,39)],3.5)
 mid=loft([(-15,29.407,21.299,24.068,1.04),(-12,29.16,21,24.25,1.04),(-9,28.78,19.5,25.65,1.04),(-5,28.14,16.4,29.46,1.04),(0,28,13.6,32.8,1.04),(5.7,28,11.86,35.9,1.04),(11,28,11.87,36.86,1.04),(16.98,27.99,11.999,37.99,1.04)],3.5)
 # Rear shoulder. Preserve the actual axle cutout, including its edge radii.
 r=fill([(34,32.7,20,14,39.8),(41,34.4,18,14,39.2),(45.9,33.45,17,13,37.4),(51,26.7,20,11,35.3),(57,23.69,20,10,33.5),(63,21,19,7,33.4),(70,19.8,17.5,7,30.6),(73,19.8,16.5,7,30),(77,19.8,12,7,26),(82,19.8,6,7,20.5)])
 rear=loft([(34,32.245,12.999,38.582,1.04),(36,32.5,12.92,38.39,1.04),(41,29.3,12.28,37.55,1.04),(46,25.2,11,35.97,1.04),(52,23.12,9.1,34,1.04),(58,21,7.32,32.76,1.04),(63,19.47,6.3,31.66,1.04),(68,19.47,6,30.42,1.04),(72.5,19.47,6,28.81,1.04),(77,19.47,6,24.68,1.04),(82,19.47,6,19.19,1.04)])
 port=pair(box(63.2,70.25,19.47,30,0,16))
 return ((s+f+c+(r-port))-front-mid-rear).simplify(.000006)
if __name__=='__main__':
 s=M(t.load(O/'V115-shell.stl'));b=redesign(s)
 print(s.volume(),b.volume(),b.status(),flush=True)
 save(b,'V116-shell')
