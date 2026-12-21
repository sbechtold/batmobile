from check import *
from scipy import ndimage as ndi
from vtk.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray
def fix(f):
 rr=vtk.vtkSTLReader();rr.SetFileName(str(f));rr.Update();p=rr.GetOutput()
 xyz=vtk_to_numpy(p.GetPoints().GetData());ff=vtk_to_numpy(p.GetPolys().GetConnectivityArray()).reshape(-1,3)
 pts,idx,inv=np.unique(np.round(xyz,5),axis=0,return_index=True,return_inverse=True);tri=inv[ff]
 valid=(tri[:,0]!=tri[:,1])&(tri[:,0]!=tri[:,2])&(tri[:,1]!=tri[:,2]);tri=tri[valid]
 _,iv,counts=np.unique(np.sort(tri,axis=1),axis=0,return_inverse=True,return_counts=True);tri=tri[counts[iv]==1]
 # remove exact duplicated opposed sheets emitted by CAD tessellator
 points=vtk.vtkPoints();points.SetData(numpy_to_vtk(pts,deep=True));cells=vtk.vtkCellArray()
 cells.SetData(numpy_to_vtkIdTypeArray(np.arange(0,3*(len(tri)+1),3,dtype=np.int64),deep=True),numpy_to_vtkIdTypeArray(tri.astype(np.int64).ravel(),deep=True))
 pp=vtk.vtkPolyData();pp.SetPoints(points);pp.SetPolys(cells)
 norm=vtk.vtkPolyDataNormals();norm.SetInputData(pp);norm.ConsistencyOn();norm.AutoOrientNormalsOn();norm.SplittingOff();norm.Update()
 wr=vtk.vtkSTLWriter();wr.SetFileName(str(f));wr.SetInputConnection(norm.GetOutputPort());wr.SetFileTypeToBinary();wr.Write()
 meshcheck(f)
def shell_relief():
 s=shell.copy();ch=raster(F/'batmobile-front-drive-chassis-v6-assembly.stl')
 # full cylinders at motor/battery and cover posts. Additional .60 radial clearance.
 x=v.X[None,None,:];y=v.Y[None,:,None];z=v.Z[:,None,None]
 raw=np.zeros(v.SHAPE,bool)
 for xx in r.MOTOR_X:
  for yy in [d.MY-r.MOFF,d.MY+r.MOFF]:raw|=((x-xx)**2+(y-yy)**2<=4.6**2)&(z<=r.MPAD+.7)&(z>=5.8)
 for xx in r.BAT_X:
  for yy in [-r.BOFF,r.BOFF]:raw|=((x-xx)**2+(y-yy)**2<=4.6**2)&(z<=r.BPAD+.7)&(z>=5.8)
 for xx in KX:
  for yy in KY:raw|=((x-xx)**2+(y-yy)**2<=3.9**2)&(z<=KTOP+.7)&(z>=5.8)
 # only lower internal rib regions; all removed material is inside outer side body walls.
 dropped=s&raw;print('shell pocket relief mm3',round(dropped.sum()*v.H**3,2),flush=True)
 s&=~raw
 s,_,counts=v.largest(s);print('shell components after cut',np.count_nonzero(counts),flush=True)
 # same Gaussian/isosurface method as V4, no external geometry redesign
 field=ndi.gaussian_filter(s.astype(np.float32),.85)
 im=vtk.vtkImageData();im.SetDimensions(*map(int,v.N));im.SetSpacing(v.H,v.H,v.H);im.SetOrigin(*v.ORIGIN)
 im.GetPointData().SetScalars(numpy_to_vtk(field.ravel(),deep=True))
 mc=vtk.vtkFlyingEdges3D();mc.SetInputData(im);mc.SetValue(0,.5);mc.ComputeNormalsOff();mc.Update()
 # Extract largest surface (tiny isolated fragments from pocket cut cannot be printed).
 co=vtk.vtkPolyDataConnectivityFilter();co.SetInputConnection(mc.GetOutputPort());co.SetExtractionModeToLargestRegion();co.Update()
 clean=vtk.vtkCleanPolyData();clean.SetInputConnection(co.GetOutputPort());clean.SetTolerance(0.0);clean.Update()
 def valid(poly):
  edges=vtk.vtkFeatureEdges();edges.SetInputData(poly);edges.BoundaryEdgesOn();edges.NonManifoldEdgesOn();edges.FeatureEdgesOff();edges.ManifoldEdgesOff();edges.Update()
  return edges.GetOutput().GetNumberOfCells()==0
 for reduction in [.80,.65,.45,0]:
  if reduction:
   dec=vtk.vtkDecimatePro();dec.SetInputConnection(clean.GetOutputPort());dec.SetTargetReduction(reduction);dec.PreserveTopologyOn();dec.SplittingOff();dec.Update();raw=dec.GetOutput()
  else:raw=clean.GetOutput()
  print('shell reduction',reduction,'triangles',raw.GetNumberOfCells(),'valid',valid(raw),flush=True)
  if valid(raw):break
 assert valid(raw)
 norm=vtk.vtkPolyDataNormals();norm.SetInputData(raw);norm.ConsistencyOn();norm.AutoOrientNormalsOn();norm.SplittingOff();norm.Update();p=norm.GetOutput()
 n='batmobile-drive-clearance-body-v6'
 def write(p,f):
  wr=vtk.vtkSTLWriter();wr.SetFileName(str(f));wr.SetInputData(p);wr.SetFileTypeToBinary();wr.Write()
 write(p,F/(n+'-assembly.stl'))
 t=vtk.vtkTransform();t.Translate(0,0,-p.GetBounds()[4]);tf=vtk.vtkTransformPolyDataFilter();tf.SetTransform(t);tf.SetInputData(p);tf.Update()
 write(tf.GetOutput(),F/(n+'.stl'));meshcheck(F/(n+'.stl'))
 sh=raster(F/(n+'-assembly.stl'));overlap('relieved shell/chassis',sh,ch)
 overlap('relieved shell/cover',sh,raster(F/'front-drive-one-piece-cover-v6-assembly.stl'))
if __name__=='__main__':
 for n in ['batmobile-front-drive-chassis-v6.stl','batmobile-front-drive-chassis-v6-assembly.stl']:fix(F/n)
 shell_relief()
