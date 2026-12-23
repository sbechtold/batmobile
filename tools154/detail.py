from records import *
from scipy.spatial import cKDTree
a,b=map(records,['out/V153-shell.stl','out/V154-shell.stl'])
# Identify unchanged leading records even when a stay ends on a different triangle.
n=np.flatnonzero(~np.isin(key(b),key(a)))[0]
p=pts(a[~np.isin(key(a),key(b[:n]))])
x,y,z=p.transpose(2,0,1);r=np.hypot(y,z-17.9)
for k in [5.25,5.6,8.8,9.,10.5]:
 q=p[r.min(1)<k]
 if len(q):print('removed faces touching radius',k,len(q),q.min((0,1)),q.max((0,1)))
v=np.unique(pts(b[n:]).reshape(-1,3),axis=0)
d=cKDTree(v).query(v*[1,-1,1])[0]
print('mirrored vertex proximity',np.percentile(d,[50,95,99,99.9,100]))
print('most discrepant',v[d.argmax()])
import vtk
reader=vtk.vtkSTLReader();reader.SetFileName('out/V154-shell.stl');reader.Update()
loc=vtk.vtkStaticCellLocator();loc.SetDataSet(reader.GetOutput());loc.BuildLocator()
def dist(pt):
 dist2=vtk.mutable(0.)
 loc.FindClosestPoint(pt,[0.,0.,0.],vtk.mutable(0),vtk.mutable(0),dist2)
 return float(dist2)**.5
print('max reflected vertex to surface distance mm',max(dist(pt) for pt in v[d>0]*[1,-1,1]))
assert not (r.min(1)<5.36).any()
assert not ((r.min(1)>5.8)&(r.max(1)<8.88)).any()
