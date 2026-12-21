import vtk,numpy as np
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
p=np.load('vertices.npy')
f=np.load('patch.npz')['f']
mesh=vtk.vtkPolyData()
points=vtk.vtkPoints()
points.SetData(numpy_to_vtk(p,deep=True))
mesh.SetPoints(points)
cells=vtk.vtkCellArray()
cells.SetData(3,numpy_to_vtkIdTypeArray(f.ravel(),deep=True))
mesh.SetPolys(cells)
out=vtk.vtkSTLWriter()
out.SetInputData(mesh)
out.SetFileTypeToBinary()
out.SetFileName('Batmobile-V89-exterior-proof.stl')
out.Write()
