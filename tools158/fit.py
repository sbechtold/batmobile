from build import *
from scipy.spatial import cKDTree
ch=vtk.vtkSTLReader();ch.SetFileName('out/V124-chassis.stl');ch.Update()
loc=vtk.vtkStaticCellLocator();loc.SetDataSet(ch.GetOutput());loc.BuildLocator()
def distance(p):
 d=vtk.mutable(0.)
 loc.FindClosestPoint(p,[0.,0.,0.],vtk.mutable(0),vtk.mutable(0),d)
 return float(d)**.5
a=records('out/V158-shell.stl')
b=records(src)
p=pts(b);x,y,z=p.transpose(2,0,1)
keep=~mask(x,abs(y),z).all(1)
n=keep.sum()
assert np.array_equal(b[keep],a[:n])
v=np.unique(pts(a[n:]).reshape(-1,3),axis=0)
print(n,'retained byte-identical triangles')
r=np.hypot(v[:,1],v[:,2]-17.9)
assert r.min()>12.3 and abs(v[:,1]).max()<18.56
d=cKDTree(v).query(v*[1,-1,1])[0].max()
assert d<1e-5
print('Reflected vertex deviation',d)
for sign in [1,-1]:
 m=v[(v[:,1]*sign>=0)&(v[:,2]<6.5)]
 print('Distance to front mounting axis in XY',sign,np.hypot(m[:,0]+95,m[:,1]-sign*23).min())
 for name,q in [('lower patch',m),('channel',m[(abs(m[:,1])<15)&(m[:,2]>.5)])]:
  ds=np.array([distance(vv) for vv in q])
  print(name,sign,'minimum sampled vertex to chassis distance mm',ds.min(),'at',q[ds.argmin()])
