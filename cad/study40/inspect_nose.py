"""Check the review mesh and locate stock plate intrusions inside the intake."""
import vtk
from vtk.util.numpy_support import vtk_to_numpy
import numpy as np
reader=vtk.vtkSTLReader()
reader.SetFileName('build/m40/shell.stl')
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
r=np.hypot(y*(1+.29*(lambda u:u*u*(3-2*u))(np.clip((18-z)/12,0,1))),(z-18.35)*.94)
lip=x+100.1-.56*(z-5)-.076*np.maximum(0,z-22)**2
inside=(lip>1)&(r<10)&(x<-77)&(z>8)
print('Stock plate vertices inside intake envelope',inside.sum())
if inside.any():
 print('Example X Y Z',np.column_stack([x,y,z])[inside][0])
# Inspect both channels from above. A breakthrough produces a missing
# intersection or a hit on the lower body instead of the upper surface.
body=vtk.vtkSTLReader()
body.SetFileName('build/m40/shell.stl')
body.Update()
loc=vtk.vtkStaticCellLocator()
loc.SetDataSet(body.GetOutput())
loc.BuildLocator()
heights=[]
for x0 in np.arange(-71,-43,.25):
 for y0 in np.arange(11,20,.25):
  for sign in (-1,1):
   hit=[0.,0.,0.]
   assert loc.IntersectWithLine((x0,sign*y0,50),(x0,sign*y0,18),1e-6,vtk.reference(0.),hit,[0.]*3,vtk.reference(0),vtk.reference(0))
   heights.append(hit[2])
print('Vertical hits in channels above Z18',len(heights),'minimum Z',min(heights))
