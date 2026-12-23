from pathlib import Path
import numpy as np,trimesh as t,manifold3d as md,hashlib
M=md.Manifold
def solid(m):
 a=M(md.Mesh64(np.asarray(m.vertices),np.asarray(m.faces,dtype='uint64'),face_id=np.arange(len(m.faces),dtype="uint64")))
 assert a.status()==md.Error.NoError
 return a
F=np.array([1.25,1,0])/np.hypot(1.25,1)
D=np.array([1,-1.25,0])/np.hypot(1.25,1)
O=np.array([27.07,40,0])
starts=[-7.47,-6.48,-5.92,-5.91,-6.44,-7.45]
def loft(sections):
 rings=[]
 for depth,u,z in sections:
  rings.append(O+np.outer(u,F)+depth*D+np.outer(z,[0,0,1]))
 n=len(u)
 faces=[]
 for k in range(len(rings)-1):
  for i in range(n):
   a=k*n+i;b=k*n+(i+1)%n
   faces.extend([[a,b,b+n],[a,b+n,a+n]])
 last=(len(rings)-1)*n
 for i in range(1,n-1):faces.extend([[0,i+1,i],[last,last+i,last+i+1]])
 p=t.Trimesh(np.vstack(rings),faces,process=False)
 if p.volume<0:p.invert()
 assert p.is_volume
 return solid(p)
def cutter(i):
 sections=[]
 angle=np.linspace(-np.pi/2,np.pi/2,25)
 for d,r,lift in [(-.85,1.05,0),(-.39,1.05,0),(-.34,1.05,0),(-.28,.965,0),(-.21,.933,0),(.10,.911,.014),(2.34,.82,.22),(2.46,.70,.22)]:
  u=np.r_[6.72+r*np.cos(angle),starts[i]+1.05-r*np.cos(angle)]
  z=16.58-2.87*i+lift+r*np.r_[np.sin(angle),-np.sin(angle)]
  sections.append((d,u,z))
 return loft(sections)
def weight(a):
 a=np.clip(a,0,1)
 return a*a*(3-2*a)
if __name__=='__main__':
 src=Path('out/V137-shell.stl')
 assert hashlib.sha256(src.read_bytes()).hexdigest()=='eeb23a93b8cea750fd44d1c364f65ef5d2ef88000a50bf6c5315c1bca997ace5'
 m=t.load(src)
 backing=loft([(d,[-a,b,b,-a],[lo,lo,hi,hi]) for d,a,b,lo,hi in
  [(-.39,7.81,8.19,1.02,17.81),(.55,8.21,8.65,.51,18.07),(2.15,8.21,8.65,.51,18.07)]])
 a=(solid(m)+backing)-M.batch_boolean([cutter(i) for i in range(6)],md.OpType.Add)
 g=a.to_mesh64()
 v=np.array(g.vert_properties[:,:3])
 u=(v-O)@F;d=(v-O)@D;z=v[:,2]
 # Ease the join into the die face, leaving the shoulder untouched
 w=weight((u+9.05)/.99)*weight((10.45-u)/1.91)*weight((z-.25)/.74)*weight((18.125-z)/.22)
 k=(w>0)&(d>-.95)&(d<.65)
 inside=(u>=-7.8)&(u<=8.18)&(z>=1.04)&(z<=17.79)
 delta=np.interp(d,[-.95,-.39,.46,.65],[0,.39,-.46,0])
 delta[inside]=np.interp(d[inside],[-.95,-.39,-.21,.65],[0,.39,.39,0])
 v[k]+=np.outer(w[k]*delta[k],D)
 t.Trimesh(v,g.tri_verts,process=False).export('out/V138-shell.stl')
