from records import *
import trimesh as t,manifold3d as md,hashlib
path=Path('out/V151-shell.stl')
print('SHA256',hashlib.sha256(path.read_bytes()).hexdigest())
a,b,i,j=compare()
for q in (pts(a[i]),pts(b[j])):
 x,y,z=q.transpose(2,0,1)
 print('Changed bounds',x.min(),x.max(),abs(y).min(),abs(y).max(),z.min(),z.max())
 assert x.min()>-107.13 and x.max()<13.37 and abs(y).min()>23.5
 assert (abs(y[z>26])>29.3).all()
print(len(a)-len(i),'retained V150 triangles')
c=b[j]
mir=c.copy()
w=pts(mir)[:,[0,2,1]].copy();w[:,:,1]*=-1
mir[:,12:48]=w.view('u1').reshape(-1,36)
print('unpaired faces',len(np.setdiff1d(key(mir),key(c))))
mesh=t.load(path)
assert mesh.is_volume and mesh.body_count==1 and mesh.area_faces.min()>0
print('Single watertight solid',len(mesh.faces),'triangles')
def solid(m):
 s=md.Manifold(md.Mesh64(np.asarray(m.vertices),np.asarray(m.faces,dtype='uint64')))
 assert s.status()==md.Error.NoError
 return s
s=solid(mesh)
assert abs((s^solid(t.load('out/V124-chassis.stl'))).volume())<.0001
print('Full V124 fit passed')
for name,x,r,y in [('front',-72.12,13,26),('rear',66.88,15.125,31)]:
 for sign in [-1,1]:
  sweep=md.Manifold.cylinder(17.72,(r+.5)/np.cos(np.pi/360),quality=360).rotate((-90*sign,0,0)).translate((x,sign*(y-.5),r-5))
  vol=abs((sweep^s).volume())
  print(name,sign,'0.5 mm padding overlap mm^3',vol)
  assert vol<.0001
