"""Check the review mesh and locate stock plate intrusions inside the intake."""
import vtk
from vtk.util.numpy_support import vtk_to_numpy
import numpy as np
reader=vtk.vtkSTLReader()
reader.SetFileName('build/m39/shell.stl')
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
r=np.hypot(y*(1+.018*np.maximum(0,16-z)),(z-18.15)*1.065)
lip=x+100.1-.56*(z-5)-.076*np.maximum(0,z-22)**2
inside=(lip>1)&(r<13)&(x<-77)&(z>8)
print('Stock plate vertices inside intake envelope',inside.sum())
if inside.any():
 print('Example X Y Z',np.column_stack([x,y,z])[inside][0])
