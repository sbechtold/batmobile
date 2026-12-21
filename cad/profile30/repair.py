"""Resample the closed shell to remove boolean slivers, then recover planar datums."""
import numpy as np,vtk
from vtk.util.numpy_support import vtk_to_numpy
D='build/m30/'
r=vtk.vtkSTLReader();r.SetFileName(D+'styled.stl');r.Update()
st=vtk.vtkPolyDataToImageStencil();st.SetInputData(r.GetOutput())
st.SetOutputOrigin(-120.037,-49.91,1.3375);st.SetOutputSpacing(.18,.18,.175);st.SetOutputWholeExtent(0,1334,0,555,0,312)
cv=vtk.vtkImageStencilToImage();cv.SetInputConnection(st.GetOutputPort());cv.SetInsideValue(250);cv.SetOutsideValue(0);cv.SetOutputScalarTypeToUnsignedChar()
g=vtk.vtkImageGaussianSmooth();g.SetInputConnection(cv.GetOutputPort());g.SetStandardDeviation(.8);g.SetRadiusFactor(2.6)
surf=vtk.vtkFlyingEdges3D();surf.SetInputConnection(g.GetOutputPort());surf.SetValue(0,124.7);surf.ComputeNormalsOff();surf.Update()
print('surface',surf.GetOutput().GetNumberOfPoints(),flush=True)
co=vtk.vtkPolyDataConnectivityFilter();co.SetInputData(surf.GetOutput());co.SetExtractionModeToLargestRegion();co.Update()
s=vtk.vtkWindowedSincPolyDataFilter();s.SetInputData(co.GetOutput());s.SetNumberOfIterations(22);s.SetPassBand(.068);s.NormalizeCoordinatesOn();s.Update()
dec=vtk.vtkDecimatePro();dec.SetInputData(s.GetOutput());dec.SetTargetReduction(.72);dec.PreserveTopologyOn();dec.SplittingOff();dec.SetErrorIsAbsolute(1);dec.SetAbsoluteError(.032);dec.Update()
m=dec.GetOutput()
p=vtk_to_numpy(m.GetPoints().GetData())
print('decimated',len(p),flush=True)
p[p[:,2]<3.062,2]=3
mask=(abs(p[:,2]-6.5)<.055)&(abs(p[:,1])<28)
p[mask,2]=6.5
for xx in [-95,91]:
 for yy in [-23,23]:
  d=p[:,:2]-[xx,yy];r0=np.linalg.norm(d,axis=1)
  for rr,lo,hi in [(1.6,6.35,9.7),(1.15,9.81,11.79)]:
   active=(abs(r0-rr)<.14)&(p[:,2]>=lo)&(p[:,2]<=hi)
   p[active,:2]=[xx,yy]+(rr+.012)*d[active]/r0[active,None]
def save(name):
 m.GetPoints().Modified();m.Modified()
 wr=vtk.vtkSTLWriter();wr.SetFileTypeToBinary();wr.SetInputData(m);wr.SetFileName(D+name);assert wr.Write()
save('net.stl')
