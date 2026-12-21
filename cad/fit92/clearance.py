"""Sample vertical installation paths using binary VTK stencil columns."""
from pathlib import Path
import vtk,numpy as np,sys
from vtk.util.numpy_support import vtk_to_numpy
D=Path('build/m92')
s=.2
def sample(path,dz=0):
 r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update()
 b=np.array(r.GetOutput().GetBounds()).reshape(3,2)
 b[2]+=dz
 lo,hi=np.floor(b[:,0]/s).astype(int),np.ceil(b[:,1]/s).astype(int)
 ni,nj,nk=hi-lo
 st=vtk.vtkPolyDataToImageStencil()
 st.SetInputConnection(r.GetOutputPort());st.SetOutputOrigin(*((lo+.5)*s-[0,0,dz]));st.SetOutputSpacing(s,s,s);st.SetOutputWholeExtent(0,ni-1,0,nj-1,0,nk-1)
 cv=vtk.vtkImageStencilToImage();cv.SetInputConnection(st.GetOutputPort());cv.SetInsideValue(1);cv.SetOutsideValue(0);cv.SetOutputScalarTypeToUnsignedChar();cv.Update()
 a=vtk_to_numpy(cv.GetOutput().GetPointData().GetScalars()).reshape(nk,nj,ni)
 j,i=np.where(a.any(axis=0))
 return (lo[0]+i,lo[1]+j,(a.argmax(axis=0)[j,i]+lo[2])*s,(hi[2]-a[::-1].argmax(axis=0)[j,i])*s)
floor=np.full((1300,600),100.)
roof=np.zeros_like(floor)
i,j,h,t=sample(sys.argv[1],3)
floor[i+650,j+300]=h;roof[i+650,j+300]=t
for p in sorted((D/'parts').glob('*.stl')):
 if 'M2-body' in p.name:continue
 i,j,_,top=sample(p)
 gap=floor[i+650,j+300]-top
 print(p.stem,'minimum vertical drop gap mm',round(gap.min(),2))
