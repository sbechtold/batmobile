from voxel_shell import *
from vtk.util.numpy_support import numpy_to_vtkIdTypeArray
r=vtk.vtkSTLReader();r.SetFileName(str(W/'body-finished-assembly.stl'));r.Update();p=r.GetOutput()
f=vtk_to_numpy(p.GetPolys().GetConnectivityArray()).reshape(-1,3)
u,inv,c=np.unique(np.sort(f,axis=1),axis=0,return_inverse=True,return_counts=True)
good=c[inv]==1;print('opposite duplicate triangles removed',int((~good).sum()))
f=np.ascontiguousarray(f[good],dtype=np.int64); cells=vtk.vtkCellArray();cells.SetData(numpy_to_vtkIdTypeArray(np.arange(0,3*len(f)+1,3,dtype=np.int64),deep=True),numpy_to_vtkIdTypeArray(f.ravel(),deep=True))
q=vtk.vtkPolyData();q.SetPoints(p.GetPoints());q.SetPolys(cells);p=q
clean=vtk.vtkCleanPolyData();clean.SetInputData(p);clean.Update();p=clean.GetOutput()
norm=vtk.vtkPolyDataNormals();norm.SetInputData(p);norm.ConsistencyOn();norm.AutoOrientNormalsOn();norm.SplittingOff();norm.Update();p=norm.GetOutput()
e=vtk.vtkFeatureEdges();e.SetInputData(p);e.BoundaryEdgesOn();e.NonManifoldEdgesOn();e.FeatureEdgesOff();e.ManifoldEdgesOff();e.Update()
print('bad edges',e.GetOutput().GetNumberOfCells())
assert e.GetOutput().GetNumberOfCells()==0
def save(p,path):
 w=vtk.vtkSTLWriter();w.SetFileName(str(path));w.SetInputData(p);w.SetFileTypeToBinary();w.Write()
save(p,W/'body-finished-assembly.stl')
t=vtk.vtkTransform();t.Translate(0,0,-p.GetBounds()[4]);tr=vtk.vtkTransformPolyDataFilter();tr.SetTransform(t);tr.SetInputData(p);tr.Update();save(tr.GetOutput(),F/'batmobile-v3-body.stl')
