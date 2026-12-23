from build import *
import manifold3d as md
path=Path('out/V160-shell.stl')
a,b,lose,add=compare()
print(len(a)-len(lose),'unchanged oriented V159 triangles')
for v in (pts(a[lose]),pts(b[add])):
 x,y,z=v.transpose(2,0,1)
 r=np.hypot(y,z-17.9)
 print('min radial reach',r.min(),'max x',x.max(),'min z',z.min())
 print('protected rotor or lamps', ((x<-88)&(r<12.29)).sum(), ((x<-109.6)&(abs(y)>18)&(z>4.8)&(z<9.25)).sum())
 assert not (((x<-88)&(r<12.29))|((x<-109.6)&(abs(y)>18)&(z>4.8)&(z<9.25))).any()
v=np.unique(pts(b[add]).reshape(-1,3),axis=0)
mesh=t.load(path)
assert mesh.is_volume and mesh.body_count==1 and mesh.area_faces.min()>0
print('Single watertight solid',len(mesh.faces),'triangles')
def solid(m):
 s=md.Manifold(md.Mesh64(np.asarray(m.vertices),np.asarray(m.faces,dtype='uint64')))
 assert s.status()==md.Error.NoError
 return s
s=solid(mesh)
plate=t.load("out/V160-chassis.stl")
assert plate.is_volume and plate.body_count==1
ch=solid(plate)
vol=abs((s^ch).volume())
print("Shell and chassis interference",vol)
assert vol<.0001
print('Full V160 fit passed')
for name,x,r,y in [('front',-72.12,13,26),('rear',66.88,15.125,31)]:
 for sign in [-1,1]:
  sweep=md.Manifold.cylinder(17.72,(r+.5)/np.cos(np.pi/360),quality=360).rotate((-90*sign,0,0)).translate((x,sign*(y-.5),r-5))
  vol=abs((sweep^s).volume())
  print(name,sign,'0.5 mm padding overlap mm^3',vol)
  assert vol<.0001
# Reflected vertices can be on an unchanged triangle or its opposite diagonal.
reader=vtk.vtkSTLReader();reader.SetFileName(str(path));reader.Update()
loc=vtk.vtkStaticCellLocator();loc.SetDataSet(reader.GetOutput());loc.BuildLocator()
def nearest(pt):
 d=vtk.mutable(0.)
 loc.FindClosestPoint(pt,[0.,0.,0.],vtk.mutable(0),vtk.mutable(0),d)
 return float(d)**.5
q=v[cKDTree(v).query(v*[1,-1,1])[0]>1e-6]*[1,-1,1]
err=np.array([nearest(pt) for pt in q])
print('Maximum reflected vertex to full surface distance mm',err.max(),'at',q[err.argmax()])
fastener=pair(post(.1,2.,2.)+post(2.099,6.001,1.0))
inserts=pair(post(3.5,3.43,1.62))
axis=M.cylinder(52,2.6,quality=100).rotate((-90,0,0)).translate((-72.12,-26,8))
for name,test in [('M2x6 screw envelope',fastener),('insert seats',inserts),('axle vs new posts',axis^pair(post(3.5,22.55,3.6)))]:
 vol=abs((test^s).volume())+abs((test^ch).volume()) if name[:4]!='axle' else abs(test.volume())
 print(name,'overlap',vol)
 assert vol<.0001
