from pathlib import Path
import sys
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'rev4'))
from voxel_shell import *
P=Path(__file__).resolve().parent
from vtk.util.numpy_support import vtk_to_numpy
import shutil
def raster(path):
 r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update();p=r.GetOutput()
 b=np.array(p.GetBounds()).reshape(3,2).T
 shutil.copy(path,W/'components'/path.name)
 sl,m=materialize(dict(bounds=b.tolist(),file=path.name));full=np.zeros(SHAPE,bool);full[sl]=m
 return full
s=raster(P.parent/'rev5/out/batmobile-drive-clearance-body-v4-assembly.stl')
for f in sorted((P/'out').glob('*assembly.stl')):
 if 'screw-down' in f.name:continue
 a=raster(f);k,j,i=np.where(a&s);print(f.name,'shell overlap',round(len(k)*H**3,3), 'bounds',[(float(t.min()),float(t.max())) for t in [X[i],Y[j],Z[k]]] if len(k) else '-',flush=True)
for f in sorted((P/'out').glob('*.stl')):
 if 'assembly' in f.name:continue
 r=vtk.vtkSTLReader();r.SetFileName(str(f));r.Update();p=r.GetOutput()
 ff=vtk_to_numpy(p.GetPolys().GetConnectivityArray()).reshape(-1,3)
 e=np.sort(ff[:,[[0,1],[1,2],[2,0]]].reshape(-1,2),axis=1);_,ct=np.unique(e,axis=0,return_counts=True)
 con=vtk.vtkPolyDataConnectivityFilter();con.SetInputData(p);con.SetExtractionModeToAllRegions();con.Update()
 print(f.name,'bad edges',int((ct!=2).sum()),'regions',con.GetNumberOfExtractedRegions(),flush=True)
