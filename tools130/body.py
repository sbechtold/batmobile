from pathlib import Path
import hashlib,numpy as np,trimesh as t,manifold3d as md
M=md.Manifold
def solid(m):
 a=M(md.Mesh64(np.asarray(m.vertices),np.asarray(m.faces,dtype='uint64'),face_id=np.arange(len(m.faces),dtype="uint64")))
 assert a.status()==md.Error.NoError
 return a
def box(x0,x1,y0,y1,z0,z1):
 return M.cube((x1-x0,y1-y0,z1-z0)).translate((x0,y0,z0))
def panel():
 # Rear face is recessed 0.36 from the existing outlet plates.
 section=[(91.665,.04),(96.47,.04),(97.05,.62),(97.05,8.53),(96.72,8.86),(91.665,8.86)]
 skin=md.CrossSection([section]).extrude(66.4).rotate((90,0,0)).translate((0,33.2,0))
 # Keep the chassis pocket intact and bury the inner edges inside the shell.
 core=box(91.66,98,-12.08,12.08,-1,10)+box(95.04,98,-34,34,-1,10)
 skin=skin^core
 # Circular recess and a 45 degree rim around the original nozzle.
 bore=md.CrossSection([[(0,90),(9.67,90),(9.67,96.62),(10.27,97.22),(0,97.22)]]).revolve(192).rotate((0,90,0)).translate((0,0,11.45))
 return skin-bore
if __name__=='__main__':
 src=Path('out/V129-shell.stl')
 assert hashlib.sha256(src.read_bytes()).hexdigest()=='0e326e9e2b359a2d250e831be9c3e6d5e38ea431d541cb417e7d822282fee510'
 m=t.load(src)
 orig=solid(m)
 b=panel()
 new=orig+b
 print('Added volume',new.volume()-orig.volume(),new.status(),new.num_tri(),flush=True)
 g=new.to_mesh64()
 dest=Path('out/V130-shell.stl')
 t.Trimesh(g.vert_properties[:,:3],g.tri_verts,process=False).export(dest)
 n=t.load(dest)
 print(n.is_volume,n.body_count,len(n.faces),n.area_faces.min(),n.bounds,flush=True)
 print(hashlib.sha256(dest.read_bytes()).hexdigest())
