from records import *
import trimesh as t,manifold3d as md,hashlib,sys
M=md.Manifold
def solid(m):
 o=M(md.Mesh64(np.asarray(m.vertices),np.asarray(m.faces,dtype='uint64'),face_id=np.arange(len(m.faces),dtype='uint64')))
 assert o.status()==md.Error.NoError
 return o
def save(o,path):
 g=o.to_mesh64()
 m=t.Trimesh(g.vert_properties[:,:3],g.tri_verts,process=False)
 print(path,len(m.faces),m.area_faces.min(),flush=True)
 m.export(path)
def arch(stations,base):
 # Stations are (lateral coordinate, horizontal radius, vertical radius).
 n=144
 ang=np.linspace(0,np.pi,n+1)
 layers=[]
 for y,r,h in stations:
  xx=np.r_[r,r*np.cos(ang),-r]
  zz=np.r_[base,10.15+h*np.sin(ang),base]
  layers.append(np.c_[xx+-72.12,np.full(len(xx),y),zz])
 k=len(xx);f=[]
 for j in range(len(layers)-1):
  for i in range(k):
   a=j*k+i;b=j*k+(i+1)%k
   f.extend([(a,b,b+k),(a,b+k,a+k)])
 last=k*(len(layers)-1)
 for i in range(1,k-1):f.extend([(0,i+1,i),(last,last+i,last+i+1)])
 p=t.Trimesh(np.vstack(layers),f)
 if p.volume<0:p.invert()
 assert p.is_volume
 return solid(p)
def both(o):return o+o.mirror((0,1,0))
if __name__=='__main__':
 src=Path('out/V150-shell.stl')
 assert hashlib.sha256(src.read_bytes()).hexdigest()=='97db48655386c65225b31e57ca409365df97f6ef3354474e931bf1f334532e17'
 # Fill the irregular well up to a flat blank before boring the new arch.
 blank=arch([(26.25,17.55,16.45),(38.15,17.55,16.45),(43.2,17.55,16.45)],.0)
 save(solid(t.load(src))+both(blank),'out/blank151.stl')
