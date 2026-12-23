from build import *
import manifold3d as md
path=Path('out/V153-shell.stl')
a,b=records(src),records(path)
n=1175636
assert np.isin(b[:n].view('V50').ravel(),a.view('V50').ravel()).all()
lost=a[~np.isin(a.view('V50').ravel(),b[:n].view('V50').ravel())]
for q in [lost,b[n:]]:
 x,y,z=pts(q).transpose(2,0,1)
 assert (abs(y)>24.71).all() and x.min()>-92 and x.max()<-41 and z.min()>=0 and z.max()<28.8
 outside=~(mask(x,abs(y),z)|((abs(y)>36)&(z<2.5)))
 # Long foot triangles share vertices at the back of the bore. New planar samples may sit inside a boundary chord.
 feet=(abs(rad(x,z)-R)<.001)&(z<.04)
 wall=(abs(abs(y)-D)<.00001)&(rad(x,z)>6.21)&(rad(x,z)<6.31)
 assert np.all(~outside|feet|wall)
c=b[n:]
p=pts(c)
u,v=np.split(p,2)
assert np.array_equal(u*[1,-1,1],v[:,[0,2,1]])
print(n,'byte-identical V152 records. Exact XZ reflection of',len(u),'faces per side.')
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
