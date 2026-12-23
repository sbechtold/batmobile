from build import *
from scipy.spatial import cKDTree
ch=vtk.vtkSTLReader();ch.SetFileName('out/V124-chassis.stl');ch.Update()
loc=vtk.vtkStaticCellLocator();loc.SetDataSet(ch.GetOutput());loc.BuildLocator()
def distance(p):
 d=vtk.mutable(0.)
 loc.FindClosestPoint(p,[0.,0.,0.],vtk.mutable(0),vtk.mutable(0),d)
 return float(d)**.5
a,b,lose,add=compare()
for title,faces in [('before',pts(a[lose])),('after',pts(b[add]))]:
 v=np.unique(faces.reshape(-1,3),axis=0)
 x,y,z=v.T
 print(title,len(v),'vertices')
 for label,q in [('insert', (abs(x+95)<3.0)&(abs(abs(y)-23)<3)&(z<11)),('lamps',(x<-109.5)&(abs(y)>18)&(z>4.8)&(z<9.25)),('rotor / stays',np.hypot(y,z-17.9)<12.29),('chassis seat',(x>=-99.8)&(abs(y)>18.6)&(z<3.6)),('vent slots',(x>-85.7)&(z>28))]:
  print(label,q.sum())
 print('max mirror distance',cKDTree(v).query(v*[1,-1,1])[0].max())
for sign in [1,-1]:
 m=v[(v[:,1]*sign>=0)&(v[:,2]<6.5)]
 print('Distance to front mounting axis in XY',sign,np.hypot(m[:,0]+95,m[:,1]-sign*23).min())
 ds=np.array([distance(vv) for vv in m])
 print('lower enclosure',sign,'minimum sampled vertex to chassis distance mm',ds.min(),'at',m[ds.argmin()])
