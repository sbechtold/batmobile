"""V36 vertical insertion check including M2 heads, on a 0.10 mm grid."""
from build import *
import numpy as np
from vtk.util.numpy_support import vtk_to_numpy
r=vtk.vtkSTLReader()
r.SetFileName('build/m36/Batmobile-V36-shell.stl')
r.Update()
assert r.GetOutput().GetNumberOfCells()>0
for x,z,cy,pad,L in stations:
    for sign in [-1,1]:
        y=cy*sign
        grid=vtk.vtkPolyDataToImageStencil()
        grid.SetInputConnection(r.GetOutputPort())
        grid.SetOutputOrigin(x-6.15,y-2.65,-2.95)
        grid.SetOutputSpacing(.1,.1,.1)
        grid.SetOutputWholeExtent(0,123,0,53,0,int(10*(z+6.3)))
        v=vtk.vtkImageStencilToImage()
        v.SetInputConnection(grid.GetOutputPort())
        v.SetInsideValue(1)
        v.SetOutsideValue(0)
        v.SetOutputScalarTypeToUnsignedChar()
        v.Update()
        a=vtk_to_numpy(v.GetOutput().GetPointData().GetScalars())
        print('V36 shell drop over cap and heads',x,y,a.sum())
        assert not a.any()
