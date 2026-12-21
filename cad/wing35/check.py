import sys,vtk,numpy as np
from pathlib import Path
from vtk.util.numpy_support import vtk_to_numpy
D=Path('build/m35');P=Path(__file__).resolve().parent
def read(name):
 r=vtk.vtkSTLReader();r.SetFileName(str(D/name));r.Update();p=r.GetOutput()
 e=vtk.vtkFeatureEdges();e.SetInputData(p);e.FeatureEdgesOff();e.ManifoldEdgesOff();e.Update()
 co=vtk.vtkPolyDataConnectivityFilter();co.SetInputData(p);co.SetExtractionModeToAllRegions();co.Update()
 print(name,'faces',p.GetNumberOfCells(),'open/nonmanifold edges',e.GetOutput().GetNumberOfCells(),'regions',co.GetNumberOfExtractedRegions(),flush=True)
 assert p.GetNumberOfCells()>0 and e.GetOutput().GetNumberOfCells()==0 and co.GetNumberOfExtractedRegions()==1
 return p
p=read('shell.stl')
print(p.GetBounds())
h=.25
x=np.arange(-120,120,h)+.125;y=np.arange(-50,50,h)+.125;z=np.arange(0,62,h)+.125
def grid(p,dz=0):
 st=vtk.vtkPolyDataToImageStencil();st.SetInputData(p);st.SetOutputOrigin(x[0],y[0],z[0]-dz);st.SetOutputSpacing(h,h,h);st.SetOutputWholeExtent(0,len(x)-1,0,len(y)-1,0,len(z)-1);st.Update()
 cv=vtk.vtkImageStencilToImage();cv.SetInputConnection(st.GetOutputPort());cv.SetInsideValue(1);cv.SetOutsideValue(0);cv.SetOutputScalarTypeToUnsignedChar();cv.Update()
 return vtk_to_numpy(cv.GetOutput().GetPointData().GetScalars()).reshape(len(z),len(y),len(x)).astype(bool)
errors=[]
def hits(label,q):
 print(label,q.sum(),end='',flush=True)
 if q.any():
  errors.append(label)
  k,j,i=np.where(q)
  print([(a.min().item(),a.max().item()) for a in (x[i],y[j],z[k])],flush=True)
 else:print('',flush=True)
b=grid(p)
# Sample contiguous roof material from the outside of the hood.
strip=b[:,abs(y)<14,:][:,:,(x>=-47)&(x<=-10)]
rev=strip[::-1]
outer=rev.argmax(axis=0)
inside=(~rev & (np.arange(len(z))[:,None,None]>outer)).argmax(axis=0)
t=(inside-outer)*h
j,i=np.unravel_index(t.argmin(),t.shape)
print("Min sampled vertical roof depth, mm",t.min(),"at",x[(x>=-47)&(x<=-10)][i],y[abs(y)<14][j])
# Throat must have continuous backing in front of the flush plate.
assert b[(z>5.9)&(z<8.1)][:,abs(y)<2][:,:, (x>-89.8)&(x<-87.6)].all()
print("Lower turbine backing checked")
for xx,track,radius in [(-72.12,68,13.),(66.88,78,15.125)]:
 rad=(x[None,None,:]-xx)**2+np.maximum(z[:,None,None]-radius,0)**2
 tire=(rad<=(radius+.2)**2)&(abs(abs(y[None,:,None])-track/2)<=8.2)
 hits('axle',b&(rad<2.6**2));hits('wheel',b&tire)

c=grid(read('chassis.stl'))
hits('chassis drop',b&np.maximum.accumulate(c[::-1],0)[::-1])
for path in [*list((P.parent/'rev6/out').glob('*strap-[01]-assembly.stl')),*list((P.parent/'rev7/cleanup-v10').glob('*visual.stl')),P.parent/'rev7/cleanup-v10/front-drive-one-piece-cover-v8-flange-relief-assembly.stl',P.parent/'rev5/out/front-drive-compound-gear-test-assembly.stl',P.parent/'rev7/bicone-v8/front-axle-bicone-gear-v8-tight-assembly.stl']:
 rr=vtk.vtkSTLReader();rr.SetFileName(str(path));rr.Update()
 dz=0 if 'battery' in path.name else 3.0
 hw=grid(rr.GetOutput(),dz)
 hits(path.name,b&np.maximum.accumulate(hw[::-1],0)[::-1])
 hits('against chassis',hw&c)
 if path.name=='motor-strap-0-assembly.stl':
  tf=vtk.vtkTransform();tf.Translate(-78,6,0);tf.RotateZ(180)
  f=vtk.vtkTransformPolyDataFilter();f.SetInputData(rr.GetOutput());f.SetTransform(tf);f.Update()
  h2=grid(f.GetOutput(),dz)
  hits('opposite clip',b&np.maximum.accumulate(h2[::-1],0)[::-1])
  hits('clip against chassis',c&h2)
for name,xx,yy,zz,l,w in [('battery envelope',22,0,24.5,54,27),('switch envelope',80,0,13,20,6)]:
 hits(name,b&(abs(x-xx)<l/2)&(abs(y[:,None]-yy)<w/2)&(z[:,None,None]<zz))
for xx in [-95,91]:
 for yy in [-23,23]:
  radius=np.hypot(x[None,:]-xx,y[:,None]-yy)
  for r,top in [(1.58,9.75),(1.14,11.85)]:
   assert not b[z<top][:,radius<r].any()
  assert b[(z>6.5)&(z<8.25)][:,(radius>1.8)&(radius<3.6)].all()
  print('Seat and pilot verified',xx,yy)
for name in ['rim.stl','tire.stl','front-tire.stl','Batmobile-V35-shell.stl','Batmobile-V35-chassis.stl',*sorted(D.glob('axles/*.stl'))]:
 part=read(Path(name).relative_to(D) if isinstance(name,Path) else name)
 assert abs(part.GetBounds()[4])<1e-5
assert not errors,errors
for path in ["Batmobile-V35-shell.stl"]:
 t=np.memmap(D/path,dtype=[('n','f4',3),('v','f4',(3,3)),('tag','u2')],mode='r',offset=84)['v']
 flat=t[(abs(t[:,:,2])<1e-5).all(1)].astype(float)
 area=np.linalg.norm(np.cross(flat[:,1]-flat[:,0],flat[:,2]-flat[:,0]),axis=1).sum()/2
 print(path,'bed area mm2',round(area,1),'bed extent mm',np.ptp(flat.reshape(-1,3),axis=0))
 if 'V35' in path:assert area>2500 and np.ptp(flat[:,:,0])>217
