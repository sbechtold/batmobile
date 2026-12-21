from voxel_shell import *
r=vtk.vtkSTLReader();r.SetFileName(str(W/'body-before-smooth.stl'));r.Update()
s=vtk.vtkWindowedSincPolyDataFilter();s.SetInputConnection(r.GetOutputPort());s.SetNumberOfIterations(25);s.SetPassBand(.10);s.NormalizeCoordinatesOn();s.FeatureEdgeSmoothingOff();s.BoundarySmoothingOff();s.NonManifoldSmoothingOff();s.Update()
# Clamp displacement to 0.12 mm; protect mating plane and all internal clearance geometry.
p0=r.GetOutput();p1=s.GetOutput();v0=vtk_to_numpy(p0.GetPoints().GetData());v1=vtk_to_numpy(p1.GetPoints().GetData());delta=v1-v0;mag=np.linalg.norm(delta,axis=1);fac=np.minimum(1.,.12/np.maximum(mag,1e-12));fac[v0[:,2]<30]=0.0;v1[:]=v0+delta*fac[:,None];p1.GetPoints().Modified()
c=vtk.vtkCleanPolyData();c.SetInputConnection(s.GetOutputPort());c.ToleranceIsAbsoluteOn();c.SetAbsoluteTolerance(.0001);c.ConvertPolysToLinesOff();c.ConvertLinesToPointsOff();c.Update()
n=vtk.vtkPolyDataNormals();n.SetInputConnection(s.GetOutputPort());n.ConsistencyOn();n.AutoOrientNormalsOn();n.SplittingOff();n.Update();p=n.GetOutput()
e=vtk.vtkFeatureEdges();e.SetInputData(p);e.BoundaryEdgesOn();e.NonManifoldEdgesOn();e.FeatureEdgesOff();e.ManifoldEdgesOff();e.Update();print('bad edges',e.GetOutput().GetNumberOfCells(),flush=True);assert e.GetOutput().GetNumberOfCells()==0
def save(p,path):
 w=vtk.vtkSTLWriter();w.SetFileName(str(path));w.SetInputData(p);w.SetFileTypeToBinary();w.Write()
save(p,W/'body-finished-assembly.stl')
t=vtk.vtkTransform();t.Translate(0,0,-p.GetBounds()[4]);tr=vtk.vtkTransformPolyDataFilter();tr.SetTransform(t);tr.SetInputData(p);tr.Update();save(tr.GetOutput(),F/'batmobile-v3-body.stl')
