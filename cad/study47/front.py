"""Run with Blender on private V47 study, then run with Python + scipy and VTK."""
import sys,numpy as np
from pathlib import Path
p=Path(sys.argv[-1]).resolve()
if 'bpy' in sys.modules:
 import bpy
 blocks=[]
 for o in bpy.context.scene.objects:
  if o.type!='MESH' or not o.visible_get() or o.name.startswith(('rim','front-tire','tire')): continue
  m=o.data
  m.calc_loop_triangles()
  a=np.empty(len(m.loop_triangles)*3,'i')
  m.loop_triangles.foreach_get('vertices',a)
  t=np.array([tuple(o.matrix_world@v.co) for v in m.vertices])[a.reshape(-1,3)]
  t=t[t[:,:,0].min(1)<4]
  if len(t):
   print(o.name,t.min((0,1)),t.max((0,1)))
   blocks.append(t)
 np.save(p/'tri.npy',np.concatenate(blocks))
else:
 import scipy.ndimage as nd, vtk
 from vtk.util.numpy_support import numpy_to_vtk
 step=.18
 grid=np.zeros((665,500,250),bool)
 # Sample every triangle continuously, including steep and overhanging faces.
 def stamp(t):
  if not len(t): return
  a,b,c=t.transpose(1,0,2)
  d=np.array([np.abs(q-r).max(1) for q,r in [(a,b),(b,c),(c,a)]])
  done=d.max(0)<.92
  xyz=np.rint(t[done].reshape(-1,3)).astype('i')
  grid[tuple(xyz[xyz[:,0]<662].T)]=1
  u=t[~done]
  if not len(u): return
  idx=d[:,~done].argmax(0)
  x,y,z=u[np.arange(len(u))[:,None],(idx[:,None]+np.arange(3))%3].transpose(1,0,2)
  mid=.5*(x+y)
  both=np.concatenate([np.stack([x,mid,z],axis=1),np.stack([mid,y,z],axis=1)])
  for sub in np.array_split(both,1+len(both)//80000): stamp(sub)
 tri=(np.load(p/'tri.npy')+np.array([114,44.8,-1]))/step
 for t in np.array_split(tri,90): stamp(t)
 print('sampled',grid.sum(),flush=True)
 # Back the overlapping study skins and cap the review section.
 for j in range(176,660):
  a=grid[j]
  lo=a.argmax(1)
  hi=249-a[:,::-1].argmax(1)
  k=np.arange(250)
  a|=a.any(1)[:,None]&(k>=lo[:,None])&(k<=hi[:,None])
 grid[636:]=False
 grid=nd.binary_dilation(grid,iterations=2)
 grid=nd.binary_fill_holes(grid)
 print('filled',grid.sum(),flush=True)
 grid=nd.binary_erosion(grid,iterations=2)
 grid[636:]=False
 del tri,a
 im=vtk.vtkImageData()
 im.SetDimensions(*grid.shape[::-1])
 im.SetSpacing(step,step,step)
 data=nd.gaussian_filter(grid.astype('uint8')*250,.85)
 del grid
 im.GetPointData().SetScalars(numpy_to_vtk(data.ravel()))
 iso=vtk.vtkFlyingEdges3D()
 iso.SetInputData(im)
 iso.SetValue(0,124.5)
 cc=vtk.vtkPolyDataConnectivityFilter()
 cc.SetInputConnection(iso.GetOutputPort())
 cc.SetExtractionModeToLargestRegion()
 smooth=vtk.vtkWindowedSincPolyDataFilter()
 smooth.SetInputConnection(cc.GetOutputPort())
 smooth.SetNumberOfIterations(40)
 smooth.SetPassBand(.022)
 smooth.NormalizeCoordinatesOn()
 # (z,y,x) to (x,y,z), correct handedness by mirroring y too.
 tr=vtk.vtkTransform()
 tr.RotateY(90)
 tr.RotateX(180)
 # Explicit mapping ensures up is positive.
 tr.SetMatrix([0,0,1,0,0,-1,0,44.8,1,0,0,0,0,0,0,1])
 out=vtk.vtkTransformPolyDataFilter()
 out.SetTransform(tr)
 out.SetInputConnection(smooth.GetOutputPort())
 out.Update()
 tr.PostMultiply()
 tr.Translate(0,0,-out.GetOutput().GetBounds()[4])
 path=str(p/'Batmobile-V47-nose.stl')
 w=vtk.vtkSTLWriter()
 w.SetFileName(path)
 w.SetInputConnection(out.GetOutputPort())
 w.SetFileTypeToBinary()
 w.Write()
 read=vtk.vtkSTLReader()
 read.SetFileName(path)
 read.Update()
 edges=vtk.vtkFeatureEdges()
 edges.SetInputConnection(read.GetOutputPort())
 edges.FeatureEdgesOff()
 edges.ManifoldEdgesOff()
 edges.Update()
 print(read.GetOutput().GetBounds(),read.GetOutput().GetNumberOfCells(),'bad edges',edges.GetOutput().GetNumberOfCells())
