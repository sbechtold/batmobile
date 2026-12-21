import sys,vtk,numpy as np
from pathlib import Path
from vtk.util.numpy_support import vtk_to_numpy
D=Path(sys.argv[1]);P=Path(__file__).resolve().parent
def read(name):
 r=vtk.vtkSTLReader();r.SetFileName(str(D/name));r.Update();p=r.GetOutput()
 e=vtk.vtkFeatureEdges();e.SetInputData(p);e.FeatureEdgesOff();e.ManifoldEdgesOff();e.Update()
 co=vtk.vtkPolyDataConnectivityFilter();co.SetInputData(p);co.SetExtractionModeToAllRegions();co.Update()
 print(name,'faces',p.GetNumberOfCells(),'open/nonmanifold edges',e.GetOutput().GetNumberOfCells(),'regions',co.GetNumberOfExtractedRegions(),flush=True)
 return p
p=read('v25-assembly.stl')
q=read('Batmobile-V25-shell.stl')
a=np.load(P.parent/'rev7/hood-v22/export-mask.npz')['shell']
h=.3;origin=(-120.15,-49.95,-3.25)
z,y,x=[origin[k]+np.arange(a.shape[2-k])*h for k in (2,1,0)]
st=vtk.vtkPolyDataToImageStencil();st.SetInputData(p);st.SetOutputOrigin(*origin);st.SetOutputSpacing(h,h,h);st.SetOutputWholeExtent(0,len(x)-1,0,len(y)-1,0,len(z)-1);st.Update()
cv=vtk.vtkImageStencilToImage();cv.SetInputConnection(st.GetOutputPort());cv.SetInsideValue(1);cv.SetOutsideValue(0);cv.SetOutputScalarTypeToUnsignedChar();cv.Update()
b=vtk_to_numpy(cv.GetOutput().GetPointData().GetScalars()).reshape(a.shape).astype(bool)
print('changes under z8',np.sum((a!=b)[z<8]))
for sign in [-1,1]:
 for w in [a,b]:
  u=w[:,(y*sign>=22.5)&(y*sign<=24.9),:][:,:,(x>47)&(x<86)]
  print(sign,'old' if w is a else 'new','open columns',(~u.any(0)).sum(),'thin under 2 mm',(u.sum(0)*h<2).sum(),'min total',u.sum(0).min()*h)
for xx,zz,od,track,width in [(-72.12,10.,20,64,12),(66.88,15.125,30.25,78,16)]:
 rad=(x[None,None,:]-xx)**2+np.maximum(z[:,None,None]-zz,0)**2
 tire=(rad<=(od/2+.2)**2)&(abs(abs(y[None,:,None])-track/2)<=width/2+.2)
 print('wheel',xx,'axle and tire swept intersections',(b&(rad<2.6**2)).sum(),(b&tire).sum())
np.savez_compressed(D/'mask25.npz',shell=b)
for path in [P.parent/'rev7/front-bore-v14/batmobile-front-drive-chassis-v14-front-bore-5p5-assembly.stl',*list((P.parent/'rev6/out').glob('*strap-[01]-assembly.stl')),*list((P.parent/'rev7/cleanup-v10').glob('*visual.stl')),P.parent/'rev7/cleanup-v10/front-drive-one-piece-cover-v8-flange-relief-assembly.stl',P.parent/'rev5/out/front-drive-compound-gear-test-assembly.stl',P.parent/'rev7/bicone-v8/front-axle-bicone-gear-v8-tight-assembly.stl']:
 rr=vtk.vtkSTLReader();rr.SetFileName(str(path));rr.Update()
 assert rr.GetOutput().GetNumberOfCells()
 st.SetInputData(rr.GetOutput());cv.Update()
 hw=vtk_to_numpy(cv.GetOutput().GetPointData().GetScalars()).reshape(a.shape).astype(bool)
 hits=(b&np.maximum.accumulate(hw[::-1],0)[::-1]).sum()
 print(path.name,'drop-on interference voxels',hits,flush=True)
 assert hits==0
for xx in [-95,91]:
 for yy in [-23,23]:
  assert not np.any((a!=b)[:,(x[None,:]-xx)**2+(y[:,None]-yy)**2<4.1**2][:int((17+3.25)/.3)])
print('Four mount neighborhoods unchanged through Z17 on 0.30 mm grid.')
