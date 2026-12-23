from build import *
import vtk
import manifold3d as md
path=Path('out/V161-shell.stl')
a,b,lose,add=compare()
print(len(a)-len(lose),'unchanged oriented V160 triangles')
for v in [pts(a[lose]),pts(b[add])]:
 m=select(v,'hood')|select(v,1)|select(v,-1)
 assert m.all()
 print('All changed triangles confined to hood or cover footprints',len(m))
 x,y,z=v.transpose(2,0,1)
 print('minimum intake radius near nose',np.hypot(y,z-17.9)[x<-89].min())
 assert (x>-94).all() and (z>26).all()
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
def thickness(x,y):
 hits=vtk.vtkPoints()
 loc.IntersectWithLine([-x,y,50],[-x,y,-2],1e-7,hits,vtk.vtkIdList(),vtk.vtkGenericCell())
 h=sorted(set(round(hits.GetPoint(i)[2],5) for i in range(hits.GetNumberOfPoints())),reverse=True)
 return h[0]-h[1]
for label,points in [('nose slots',[(x+.0114*y*y,y) for x in [81.31,83.99] for y in np.arange(4.5,14.6,.13)]),('louvers',[(34.74+2.24*i-.85,y) for i in np.arange(-2.5,3) for y in np.arange(25.75,31.22,.16)]),('latches',[(x,28.46+i) for x in np.arange(54.86,58.15,.13) for i in [-1.79,1.79]])]:
 print(label,'minimum sampled vertical material',min(thickness(x,y*s) for x,y in points for s in [-1,1]))
