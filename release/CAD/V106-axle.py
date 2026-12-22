import numpy as np, manifold3d as m,math
from pathlib import Path
M=m.Manifold
rows=[(2.35,3.10,4.32,6.16,4.14),(2.59,3.21,5.10,6.65,3.91),(2.96,3.59,6.20,7.04,3.77),(4.25,4.10,5.94,8.4,4.55),(5.7,3.5,4.1,7,6)]
def profile(y,r,t,a,b,fillet=.16):
 def pt(rad,angle):return rad*np.exp(1j*np.deg2rad(angle))
 u=pt(r,a);w=pt(t,b)
 e=u+(w-u)*fillet/abs(w-u)
 h=a+math.degrees(fillet/r)
 f=pt(r,h)
 curve=[(1-k)**2*e+2*k*(1-k)*u+k*k*f for k in np.linspace(0,1,5)]
 sector=[*np.conj(curve[::-1]),*pt(t,np.linspace(-b,b,6)),*curve,*pt(r,np.linspace(h,360/14-h,9)[1:-1])]
 v=np.outer(pt(1,np.arange(14)*360/14),sector).ravel()
 return np.array([v.real,v.imag,v.real*0+10.5-y]).T
def ring(table,fillet=.16):
 levels=[profile(*row,fillet) for row in table[::-1]]
 n=len(levels[0]);l=len(levels)
 p=np.vstack(levels+[[[0,0,levels[0][0,2]],[0,0,levels[-1][0,2]]]])
 f=[]
 for i in range(n):
  j=(i+1)%n
  f.extend([(n*l,j,i),(n*l+1,i+(l-1)*n,j+(l-1)*n)])
  for k in range(l-1):
   a=i+k*n;b=j+k*n
   f.extend([(a,b,b+n),(a,b+n,a+n)])
 return M(m.Mesh64(p,np.array(f,dtype=np.uint64)))
def save(s):
 assert s.status()==m.Error.NoError and s.volume()>0
 d=s.to_mesh()
 v=d.vert_properties[d.tri_verts,:3]
 a=np.zeros(len(v),dtype='3f4,(3,3)f4,u2');a['f1']=v
 n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0])
 a['f0']=n/np.linalg.norm(n,axis=1)[:,None]
 Path('V106-axle-14T.stl').write_bytes(bytes(80)+len(v).to_bytes(4,'little')+a.tobytes())
def make(table,fillet=.16):
 s=ring(table,fillet)
 hub=M.cylinder(3.35,4.35,4.35,144)+M.cylinder(1.45,4.35,3.10,144).translate((0,0,3.35))
 socket=M.cylinder(10,4.30/math.sqrt(3),4.30/math.sqrt(3),6).translate((0,0,-1))+M.cylinder(.4,5.10/math.sqrt(3),4.30/math.sqrt(3),6).translate((0,0,-.1))
 tool=M.cylinder(3,.825,.825,64).rotate((-90,0,0)).translate((0,1.8,1.85))
 save((s+hub)-socket-tool)
if __name__=='__main__':make(rows)

