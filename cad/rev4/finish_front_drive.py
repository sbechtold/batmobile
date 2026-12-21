from voxel_shell import *
import sys
a=np.load(W/'shell-front-drive-relief.npz')['shell']; print('gaussian',flush=True)
field=ndi.gaussian_filter(a.astype(np.float32),.85)
im=vtk.vtkImageData();im.SetDimensions(*map(int,N));im.SetSpacing(H,H,H);im.SetOrigin(*ORIGIN)
im.GetPointData().SetScalars(numpy_to_vtk(field.ravel(),deep=True))
mc=vtk.vtkFlyingEdges3D();mc.SetInputData(im);mc.SetValue(0,.5);mc.ComputeNormalsOff();mc.Update();print('raw',mc.GetOutput().GetNumberOfCells(),flush=True)
dec=vtk.vtkDecimatePro();dec.SetInputConnection(mc.GetOutputPort());dec.SetTargetReduction(.84);dec.PreserveTopologyOn();dec.SplittingOff();dec.Update();print('decimated',dec.GetOutput().GetNumberOfCells(),flush=True)
norm=vtk.vtkPolyDataNormals();norm.SetInputConnection(dec.GetOutputPort());norm.ConsistencyOn();norm.AutoOrientNormalsOn();norm.SplittingOff();norm.Update();p=norm.GetOutput()
def analyze(p):
 e=vtk.vtkFeatureEdges();e.SetInputData(p);e.BoundaryEdgesOn();e.NonManifoldEdgesOn();e.FeatureEdgesOff();e.ManifoldEdgesOff();e.Update()
 c=vtk.vtkPolyDataConnectivityFilter();c.SetInputData(p);c.SetExtractionModeToAllRegions();c.Update()
 return dict(triangles=p.GetNumberOfCells(),bad_edges=e.GetOutput().GetNumberOfCells(),connected_regions=c.GetNumberOfExtractedRegions(),bounds=p.GetBounds())
def save(p,path):
 w=vtk.vtkSTLWriter();w.SetFileName(str(path));w.SetInputData(p);w.SetFileTypeToBinary();w.Write()
def transformed(p,dz):
 t=vtk.vtkTransform();t.Translate(0,0,dz);f=vtk.vtkTransformPolyDataFilter();f.SetTransform(t);f.SetInputData(p);f.Update();return f.GetOutput()
report=analyze(p); print(report,flush=True)
save(p,W/'body-finished-assembly.stl'); save(transformed(p,-p.GetBounds()[4]),F/'batmobile-v3-body.stl')
(W/'body-mesh-report.json').write_text(json.dumps(report,indent=2))
