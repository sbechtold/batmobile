from build import *
import vtk,shutil
from vtk.util.numpy_support import vtk_to_numpy
def raster(path):
 rr=vtk.vtkSTLReader();rr.SetFileName(str(path));rr.Update();poly=rr.GetOutput()
 b=np.array(poly.GetBounds()).reshape(3,2).T
 shutil.copy(path,v.W/'components'/path.name)
 sl,ma=v.materialize(dict(bounds=b.tolist(),file=path.name));full=np.zeros(v.SHAPE,bool);full[sl]=ma;return full
def overlap(name,a,b):
 k,j,i=np.where(a&b);print(name,'mm3',round(len(k)*v.H**3,3),'bounds',[(round(float(t.min()),2),round(float(t.max()),2)) for t in [v.X[i],v.Y[j],v.Z[k]]] if len(k) else '-',flush=True)
def meshcheck(f):
 rr=vtk.vtkSTLReader();rr.SetFileName(str(f));rr.Update();p=rr.GetOutput()
 ff=vtk_to_numpy(p.GetPolys().GetConnectivityArray()).reshape(-1,3)
 e=np.sort(ff[:,[[0,1],[1,2],[2,0]]].reshape(-1,2),axis=1);_,ct=np.unique(e,axis=0,return_counts=True)
 co=vtk.vtkPolyDataConnectivityFilter();co.SetInputData(p);co.SetExtractionModeToAllRegions();co.Update()
 print(f.name,'bad edges',int((ct!=2).sum()),'regions',co.GetNumberOfExtractedRegions(),flush=True)
if __name__=='__main__':
 s=raster(P.parent/'rev5/out/batmobile-drive-clearance-body-v4-assembly.stl')
 ch=raster(F/'batmobile-front-drive-chassis-v6-assembly.stl')
 cv=raster(F/'front-drive-one-piece-cover-v6-assembly.stl')
 overlap('old shell / chassis',s,ch);overlap('old shell / cover',s,cv);overlap('cover / chassis',cv,ch)
 # collision against actual gear assembly (nominal phase)
 g=raster(P.parent/'rev5/out/front-drive-compound-gear-test-assembly.stl')
 gg=raster(F/'front-axle-bevel-gear-v6-tight-assembly.stl')
 overlap('compound / cover',g,cv);overlap('compound / chassis',g,ch);overlap('axle gear / chassis',gg,ch);overlap('axle gear / cover',gg,cv)
 for f in F.glob('*.stl'):
  if 'assembly' not in f.stem:meshcheck(f)
