from build import *
import manifold3d as md
path=Path('out/V152-shell.stl')
a,b=records(src),records(path)
x,y,z=pts(a).transpose(2,0,1)
pick=mask(x,abs(y),z).all(1)
n=len(a)-pick.sum()
assert np.array_equal(a[~pick],b[:n])
c=b[n:]
x,y,z=pts(c).transpose(2,0,1)
assert mask(x,abs(y),z).all()
p=pts(c)
u,v=np.split(p,2)
assert np.array_equal(u*[1,-1,1],v[:,[0,2,1]])
print(n,'byte-identical V151 records. Exact XZ reflection of',len(u),'faces per side.')
print('Position limits',u.min((0,1)),u.max((0,1)))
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
