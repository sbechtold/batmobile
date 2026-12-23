from build import *
import vtk
import manifold3d as md
path=Path('out/V163-shell.stl')
a,b,lose,add=compare()
print(len(a)-len(lose),'unchanged oriented V162 triangles')
p=pts(records(src))
keep=~(select(p)|(reshape(p)!=p).any((1,2)))
print('V161 donor',keep.sum())
assert np.array_equal(records(src)[keep],b[:keep.sum()])
print('Unchanged source triangle records outside the patch',keep.sum())
for v in [pts(a[lose]),pts(b[add])]:
 x,y,z=v.transpose(2,0,1)
 r=np.hypot(y,z-17.9)
 print('minimum intake radius near nose',r[x<-89].min())
 print('Lower bumper candidate vertices including floor, and rotor vertices',((x<-109.6)&(abs(y)>18)&(z<9.25)).sum(),((x<-88)&(r<8.25)).sum())
v=np.unique(pts(b[add]).reshape(-1,3),axis=0)
for area in ['rotor','lamps','outside','slots']:
 def chosen(d):
  x,y,z=pts(d).transpose(2,0,1);r=np.hypot(y,z-17.9)
  return dict(rotor=(x<-88)&(r<np.where(x>=-93.3,11.25,8.25)),lamps=(x<-109.5)&(abs(y)>18)&(z<9.25)&(z>4.75),outside=(abs(y)>24)|(x>-57),slots=(abs(y)>4)&(abs(y)<14.85)&(x< -80.6-.0114*y*y)&(x> -84.62-.0114*y*y)&(z>27))[area].all(1).sum()
 print(area,chosen(a[lose]),chosen(b[add]))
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
def thickness(s,y):
 hits=vtk.vtkPoints()
 loc.IntersectWithLine([-.8*s-.6*90,y,-.6*s+.8*90],[-.8*s-.6*55,y,-.6*s+.8*55],1e-7,hits,vtk.vtkIdList(),vtk.vtkGenericCell())
 q=sorted(set(round(project(*hits.GetPoint(i))[2],5) for i in range(hits.GetNumberOfPoints())),reverse=True)
 return q[0]-q[1] if len(q)>1 else float("inf")
print('Minimum sampled material under seam along projection',min(thickness(seam(y),y) for y in np.linspace(-15.5,15.5,321)))
