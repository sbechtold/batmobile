"""Sample vertical installation paths using binary VTK stencil columns."""
from pathlib import Path
import vtk,numpy as np,sys
from vtk.util.numpy_support import vtk_to_numpy
D=Path('build/m95')
s=.125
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
floor=np.full((2100,940),100.)
roof=np.zeros_like(floor)
i,j,h,t=sample(D/"Batmobile-V95-shell.stl",3)
floor[i+1050,j+470]=h;roof[i+1050,j+470]=t
for p in sorted((D/'parts').glob('*.stl')):
 if 'M2-body' in p.name:continue
 i,j,_,top=sample(p)
 gap=floor[i+1050,j+470]-top
 print(p.stem,'minimum vertical drop gap mm',round(gap.min(),2))
 assert gap.min()>=(-.0001 if p.stem=='plate' else .12),p
for xx in (-95,91):
 for yy in (-23,23):
  I,J=np.mgrid[-32:32,-32:32]
  radius=np.hypot(I+.5,J+.5)*s
  h=floor[I+1050+int(xx/s),J+470+int(yy/s)]
  assert np.all(h[radius<1.18]>12.0) and np.all(h[radius<1.61]>=9.875)
  assert np.all(h[(radius>1.65)&(radius<3.35)]==6.5)
  print('Seated',xx,yy,'pilot and tip relief present')
# Vertical roof material. Compare V91 and V95 top heights at matching XY.
i,j,h,t=sample('build/m91/Batmobile-V91-exterior-proof.stl',3)
mask=(i>=-440)&(i<448)&(abs(j)<184)
diff=roof[1050+i,470+j]-t
print('Roof max delta',np.abs(diff[mask]).max())
assert np.max(np.abs(diff[mask]))<=s
for name,x0,x1,w in [('battery',-54,-1,21),('bridge',5,15,18),('motor',15,40,16),('pinion',41,56,11)]:
 a=(roof-floor)[1050+int(x0/s):1050+int(x1/s),470-int(w/s):470+int(w/s)]
 print(name,'min sampled vertical roof',a.min())
 assert a.min()>=2
