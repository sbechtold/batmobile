"""Create a body-only exterior proof in mm. Not a chassis release."""
import numpy as np, scipy.ndimage as nd, vtk
from vtk.util.numpy_support import numpy_to_vtk
a=np.fromfile('shell.raw','u1').reshape(1181,261,301)
x,y,z=np.ogrid[-590:591,0:261,0:301]
x=x*.2
y=y*.2
z=z*.2
# Seal small seams and fill closed interiors on a symmetric half grid.
def fill(m):
 l,n=nd.label(~m)
 return l!=l[0,0,0]
def close(m,n):
 return nd.minimum_filter(fill(nd.maximum_filter(m,n)),n)
a=close(a.astype(bool),5)
print('volume',a.sum()*.016,flush=True)
a.tofile('solid.raw')
# Retain open sheet details such as the turbine with a small material allowance.
a=fill(nd.maximum_filter(a,3))
# Clear both wheel envelopes and leave bottom-open axle relief.
for cx,cz,inner,radius in [(-72.125,13,25.2,13.9),(66.875,15.125,30.2,16.05)]:
 d=(x-cx)**2+np.maximum(z-cz,0)**2
 a[(d<radius**2)&(y>=inner)]=False
 a&=d>=3.5**2
# Arched relief for an underside inspection. No mount holes or fastener seats.
roof=17+6*np.sqrt(np.maximum(0,1-(y/21)**2))
a&=~((x>-80)&(x<83)&(y<21)&(z<roof))
a[:,:,:18]=False
a=fill(a)
l,n=nd.label(a)
sizes=np.bincount(l.ravel())[1:]
print('disconnected grid volumes',sorted(sizes*.016,reverse=True)[:8],flush=True)
a=l==1+sizes.argmax()
del l
s=nd.gaussian_filter(a.astype('f'),1.24)
del a
s=np.concatenate([s[:,:0:-1],s],axis=1)
im=vtk.vtkImageData()
im.SetDimensions(*s.shape[::-1])
im.SetSpacing(.2,.2,.2)
im.SetOrigin(0,-52,-118)
im.GetPointData().SetScalars(numpy_to_vtk(s.ravel()))
mc=vtk.vtkFlyingEdges3D()
mc.SetInputData(im)
mc.ComputeNormalsOff()
mc.SetValue(0,.4973)
mc.Update()
mesh=mc.GetOutput()
from vtk.util.numpy_support import vtk_to_numpy
pts=vtk_to_numpy(mesh.GetPoints().GetData())
pts[:]=pts[:,::-1].copy()
pts[:,2]-=pts[:,2].min()
pts[:,2]=np.maximum(0,pts[:,2]-.085)
mesh.GetPoints().Modified()
rev=vtk.vtkReverseSense()
rev.SetInputData(mesh)
rev.ReverseCellsOn()
f=vtk.vtkWindowedSincPolyDataFilter()
f.SetInputConnection(rev.GetOutputPort())
f.SetNumberOfIterations(20)
f.SetPassBand(.075)
f.NormalizeCoordinatesOn()
f.Update()
p=vtk_to_numpy(f.GetOutput().GetPoints().GetData())
p[:,2]=np.maximum(p[:,2]-.04,0)
f.GetOutput().GetPoints().Modified()
out='raw.stl'
w=vtk.vtkSTLWriter()
w.SetInputData(f.GetOutput())
w.SetFileTypeToBinary()
w.SetFileName(out)
w.Write()
print('wrote STL',flush=True)
