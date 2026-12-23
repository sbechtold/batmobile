import numpy as np,trimesh as t,manifold3d as md,hashlib
from pathlib import Path
from records import *
from build import src,dist as plan_distance,mask
path=Path('out/V150-shell.stl')
print('SHA256',hashlib.sha256(path.read_bytes()).hexdigest())
a,b=records(src),records(path)
x,y,z=pts(a).transpose(2,0,1)
i=np.flatnonzero(mask(x,abs(y),z).all(1))
j=np.arange(len(a)-len(i),len(b))
del x,y,z
assert np.array_equal(np.delete(a,i,axis=0),b[:len(a)-len(i)])
print(len(a)-len(i),'unaltered V148 records in sequence')
for tri in [pts(a[i]),pts(b[j])]:
 x,y,z=tri.reshape(-1,3).T
 assert x.min()>-21.61 and x.max()<-8 and abs(y).max()<22.13 and abs(y).min()>.86 and z.min()>25.59 and z.max()<32
 assert plan_distance(x,abs(y)).min()>.529
prev=Path('out/V149-shell.stl')
assert hashlib.sha256(prev.read_bytes()).hexdigest()=='74da3a3e91d1cf2b1dc9fe4d4f6653a992d517b78a6f81cf85beaa4d70e8fc0e'
assert j[0]==975750 and np.array_equal(records(prev)[:975750],b[:975750])
print('All 975750 V149 triangles outside the vent patches are byte-identical')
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
# Closest point on the original interior under the cockpit.
import vtk
from vtk.util.numpy_support import numpy_to_vtk
r=pts(a[:620546]) # original retained V146 records in V148
norm=np.cross(r[:,1]-r[:,0],r[:,2]-r[:,0])
x,y,z=r.mean(1).T
# All retained cavity faces under the replacement footprint, including vertical faces.
xx,yy,zz=r.transpose(2,0,1)
sel=((xx>-21.94)&(xx<41.75)&(abs(yy)<23.55)&(zz>16)).any(1)
assert not np.isin(np.flatnonzero(sel),i).any()
p=r[sel].reshape(-1,3)
data=vtk.vtkPolyData();pv=vtk.vtkPoints();pv.SetData(numpy_to_vtk(p,deep=1));data.SetPoints(pv)
cells=vtk.vtkCellArray()
for k in range(0,len(p),3):cells.InsertNextCell(3,[k,k+1,k+2])
data.SetPolys(cells)
tree=vtk.vtkStaticCellLocator();tree.SetDataSet(data);tree.BuildLocator()
closest=[0.]*3;idx=vtk.reference(0);sub=vtk.reference(0);d=vtk.reference(0.)
def dist(p):
 tree.FindClosestPoint(p,closest,idx,sub,d)
 return float(d)**.5
v=np.unique(pts(b[j]).reshape(-1,3),axis=0)
ds=np.array([dist(q) for q in v])
print('Minimum vertex distance to retained interior under footprint in mm',min(ds),v[ds.argmin()])
assert min(ds)>2
c=b[len(a)-len(i):]
mir=c.copy()
w=pts(mir)[:,[0,2,1]].copy();w[:,:,1]*=-1
mir[:,12:48]=w.view('u1').reshape(-1,36)
assert np.array_equal(np.sort(key(mir)),np.sort(key(c)))
print('Exact XZ reflection',len(c)//2,'triangles per side')
