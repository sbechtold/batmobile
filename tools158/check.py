from build import *
import manifold3d as md
path=Path('out/V158-shell.stl')
a,b,lose,add=compare()
print(len(a)-len(lose),'unchanged oriented V157 triangles')
for v in (pts(a[lose]),pts(b[add])):
 x,y,z=v.transpose(2,0,1)
 r=np.hypot(y,z-17.9)
 print('min radial reach',r.min(),'max x',x.max(),'min z',z.min())
 assert (x< -88).all() and (abs(y)<18.56).all() and (z<32.6).all() and (r>12.29).all()
v=np.unique(pts(b[add]).reshape(-1,3),axis=0)
print('maximum mirrored vertex distance',cKDTree(v).query(v*[1,-1,1])[0].max())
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
