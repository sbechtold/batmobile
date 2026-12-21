import vtk,numpy as np
from vtk.util.numpy_support import vtk_to_numpy
r=vtk.vtkSTLReader()
r.SetFileName('Batmobile-V91-exterior-proof.stl')
r.Update()
m=r.GetOutput()
print('bounds',m.GetBounds(),'faces',m.GetNumberOfCells(),flush=True)
p=vtk_to_numpy(m.GetPoints().GetData())
t=vtk_to_numpy(m.GetPolys().GetOffsetsArray())
assert np.all(np.diff(t)==3)
f=vtk_to_numpy(m.GetPolys().GetConnectivityArray()).reshape(-1,3)
a,b,c=p[f].transpose(1,0,2).astype(float)
ar=np.linalg.norm(np.cross(b-a,c-a),axis=1)
vol=np.einsum('ij,ij->',a,np.cross(b,c))/6
print('volume mm3',vol,'degenerate',sum(ar==0),flush=True)
del a,b,c
k=len(p)
u=(f*k+np.roll(f,-1,axis=1)).ravel()
v=(np.roll(f,-1,axis=1)*k+f).ravel()
u.sort();v.sort()
print('repeated directed edges',sum(np.diff(u)==0),'mismatch',sum(u!=v),flush=True)
cc=vtk.vtkPolyDataConnectivityFilter()
cc.SetInputData(m)
cc.SetExtractionModeToAllRegions()
cc.Update()
print('regions',vtk_to_numpy(cc.GetRegionSizes())[:20])
assert vol>0 and ar.min()>0 and np.all(np.diff(u)>0) and np.array_equal(u,v) and cc.GetNumberOfExtractedRegions()==1
from scipy.spatial import cKDTree
dist,idx=cKDTree(p).query(p*[1,-1,1])
def keys(g):
 a,b,c=np.sort(g,axis=1).astype('int64').T
 return np.sort((a*k+b)*k+c)
assert dist.max()==0 and np.array_equal(keys(f),keys(idx[f]))
print('XZ mirror exact for vertices and triangles')
old=vtk.vtkSTLReader()
old.SetFileName('../m90/Batmobile-V90-exterior-proof.stl')
old.Update()
orig=old.GetOutput()
v0=vtk_to_numpy(orig.GetPoints().GetData()).astype(float)
assert np.array_equal(vtk_to_numpy(orig.GetPolys().GetConnectivityArray()),f.ravel())
assert orig.GetBounds()==m.GetBounds()
x,y,z=v0.T
y=abs(y)
def fixed(label,mask):
 assert mask.any() and np.array_equal(v0[mask],p[mask])
 print(label,'fixed vertices',mask.sum())
for c0 in (-97.5,-93.7,-89.8):
 fixed('front slot '+str(c0),(abs(x+.44*z-c0)<1.48)&(z>5.35)&(z<17.45)&(y>32))
for x0,y0 in ((5,7.55),(5.65,10.7)):
 d=np.where(x<6,np.hypot(np.maximum(x0-x,0),np.maximum(y-y0,0))-12,y-y0-12)
 fixed('cockpit seal '+str(y0),(abs(d)<.59)&(x>-16)&(x<20)&(z>27))
fixed('upper body',z>=44)
fixed('base',z<.7)
fixed('rear wheel throat',(np.hypot(x-66.875,np.maximum(z-11.55,0))<=17.1)&(y>30))
# Nearest surface offsets distinguish triangle redistribution from profile changes.
loc=vtk.vtkStaticCellLocator();loc.SetDataSet(orig);loc.BuildLocator()
cid=vtk.mutable(0);sub=vtk.mutable(0);d2=vtk.mutable(0.);pt=[0.]*3
for name,w in [('front',x<-80),('rear',x>35),('cabin',abs(x)<26)]:
 dist=[]
 for a in p[w&(v0!=p).any(axis=1)]:
  loc.FindClosestPoint(a,pt,cid,sub,d2)
  dist.append(float(d2)**.5)
 print(name,'new vertices to original surface mm (median, p95, max)',np.percentile(dist,[50,95,100]))
