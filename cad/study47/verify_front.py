import sys,vtk
path=sys.argv[1]
read=vtk.vtkSTLReader()
read.SetFileName(path)
read.Update()
edges=vtk.vtkFeatureEdges()
edges.SetInputConnection(read.GetOutputPort())
edges.FeatureEdgesOff()
edges.ManifoldEdgesOff()
edges.Update()
print(read.GetOutput().GetBounds(),read.GetOutput().GetNumberOfCells(),'bad edges',edges.GetOutput().GetNumberOfCells())
assert edges.GetOutput().GetNumberOfCells()==0
assert read.GetOutput().GetNumberOfCells()>0
