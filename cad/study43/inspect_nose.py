"""Check the review mesh and locate stock plate intrusions inside the intake."""
import vtk
from vtk.util.numpy_support import vtk_to_numpy
import numpy as np
reader=vtk.vtkSTLReader()
reader.SetFileName('build/m43/shell.stl')
reader.Update()
mesh=reader.GetOutput()
edges=vtk.vtkFeatureEdges()
edges.SetInputData(mesh)
edges.FeatureEdgesOff()
edges.ManifoldEdgesOff()
edges.Update()
regions=vtk.vtkPolyDataConnectivityFilter()
regions.SetInputData(mesh)
regions.SetExtractionModeToAllRegions()
regions.Update()
print('Open or nonmanifold edges',edges.GetOutput().GetNumberOfCells())
print('Regions',regions.GetNumberOfExtractedRegions())
reader.SetFileName('print/direct-m2/Batmobile-Chassis-M2.stl')
reader.Update()
x,y,z=vtk_to_numpy(reader.GetOutput().GetPoints().GetData()).T
z=z+3
r=np.hypot(y*(1+.32*(lambda u:u*u*(3-2*u))(np.clip((18-z)/11,0,1))),(z-18.1)*.938)
lip=x+97.55-.74*(z-10)
inside=(lip>1)&(r<10)&(x<-78.2)&(z>8)
print('Stock plate vertices inside intake envelope',inside.sum())
if inside.any():
 print('Example X Y Z',np.column_stack([x,y,z])[inside][0])
# Inspect both channels from above. A breakthrough produces a missing
# intersection or a hit on the lower body instead of the upper surface.
body=vtk.vtkSTLReader()
body.SetFileName('build/m43/shell.stl')
body.Update()
loc=vtk.vtkStaticCellLocator()
loc.SetDataSet(body.GetOutput())
loc.BuildLocator()
heights=[]
for x0 in np.arange(-71,-12,.25):
 for y0 in np.arange(11,22,.25):
  for sign in (-1,1):
   hit=[0.,0.,0.]
   assert loc.IntersectWithLine((x0,sign*y0,50),(x0,sign*y0,18),1e-6,vtk.reference(0.),hit,[0.]*3,vtk.reference(0),vtk.reference(0))
   heights.append(hit[2])
print('Vertical hits in channels above Z18',len(heights),'minimum Z',min(heights))
# Sample actual shell height from center to wing. Coordinates in mm.
print('X / center / Y8 / Y12 / Y16 / Y19 / Y24 / Y27')
for xx in [-70,-60,-50,-40,-35,-30,-25,-20]:
 row=[]
 for yy in [0,8,12,16,19,24,27]:
  hit=[0.,0.,0.]
  assert loc.IntersectWithLine((xx,yy,50),(xx,yy,18),1e-6,vtk.reference(0.),hit,[0.]*3,vtk.reference(0),vtk.reference(0))
  row.append(round(hit[2],3))
 print(xx,*row)
 assert row[0]>row[1]>row[2]
# Paired longitudinal surface probes through the broad wing, clear of vents.
for path in ('build/m42/shell.stl','build/m43/shell.stl'):
 body.SetFileName(path)
 body.Update()
 loc.SetDataSet(body.GetOutput())
 loc.BuildLocator()
 for yy in (22,26,30):
  row=[]
  for xx in np.arange(-101,-78.99,.25):
   hit=[0.,0.,0.]
   assert loc.IntersectWithLine((xx,yy,48),(xx,yy,3),1e-6,vtk.reference(0.),hit,[0.]*3,vtk.reference(0),vtk.reference(0))
   row.append(hit[2])
  slope=np.diff(row)/.25
  print(path,'Y',yy,'peak adjacent slope change',round(abs(np.diff(slope)).max(),4),'min slope',round(min(slope),4))
