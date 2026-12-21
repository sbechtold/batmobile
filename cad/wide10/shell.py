"""V36 vertical insertion over the two changed rotating envelopes, 0.1 mm grid."""
from build import *
import numpy as np
from vtk.util.numpy_support import vtk_to_numpy
r=vtk.vtkSTLReader()
r.SetFileName('build/m36/Batmobile-V36-shell.stl')
r.Update()
assert r.GetOutput().GetNumberOfCells()>0
grid=vtk.vtkPolyDataToImageStencil()
grid.SetInputConnection(r.GetOutputPort())
grid.SetOutputOrigin(X-6.45,Y-3.95,-2.95)
grid.SetOutputSpacing(.1,.1,.1)
grid.SetOutputWholeExtent(0,129,0,147,0,199)
v=vtk.vtkImageStencilToImage()
v.SetInputConnection(grid.GetOutputPort())
v.SetInsideValue(1)
v.SetOutsideValue(0)
v.SetOutputScalarTypeToUnsignedChar()
v.Update()
a=vtk_to_numpy(v.GetOutput().GetPointData().GetScalars()).reshape(200,148,130)
z,y,x=np.where(a)
x=x*.1-6.45
y=y*.1-3.95
z=np.maximum(0,z*.1+.05-13)
for name,t,u,sections in [('pinion',x,y,PIN),('bi-cone',y,x,RING)]:
    for shift in ([0] if name=='pinion' else [-.2,0,.2]):
        pos=t-shift
        radius=np.interp(pos,[s[0] for s in sections],[s[2] for s in sections])
        hits=((pos>=sections[0][0])&(pos<=sections[-1][0])&(np.hypot(z,u)<=radius)).sum()
        print(name,shift,'V36 shell drop hits',hits)
        assert hits==0
