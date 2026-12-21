from voxel_shell import *
r=vtk.vtkSTLReader();r.SetFileName(str(W/'body-finished-assembly.stl'));r.Update();p=r.GetOutput()
e=vtk.vtkFeatureEdges();e.SetInputData(p);e.BoundaryEdgesOn();e.NonManifoldEdgesOn();e.FeatureEdgesOff();e.ManifoldEdgesOff();e.Update();print("bad coordinates",vtk_to_numpy(e.GetOutput().GetPoints().GetData()))
c=vtk.vtkPolyDataConnectivityFilter();c.SetInputData(p);c.SetExtractionModeToAllRegions();c.Update();print('regions',vtk_to_numpy(c.GetRegionSizes()))
for i in range(c.GetNumberOfExtractedRegions()):
 t=vtk.vtkPolyDataConnectivityFilter();t.SetInputData(p);t.SetExtractionModeToSpecifiedRegions();t.AddSpecifiedRegion(i);t.Update();q=t.GetOutput()
 e=vtk.vtkFeatureEdges();e.SetInputData(q);e.BoundaryEdgesOn();e.NonManifoldEdgesOn();e.FeatureEdgesOff();e.ManifoldEdgesOff();e.Update();print(i,q.GetNumberOfCells(),e.GetOutput().GetNumberOfCells())
