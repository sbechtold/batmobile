from check import *
from vtk.util.numpy_support import vtk_to_numpy
s=raster(d.F/'batmobile-drive-clearance-body-v4-assembly.stl')
check('relief STL vs chassis',s,ch);check('relief STL vs compound',s,g1);check('relief STL vs bevel',s,g2);check('relief STL vs motor',s,motor)
x=X[None,None,:];y=Y[None,:,None];z=Z[:,None,None]
bat=(x>=-3.5)&(x<=47.5)&(abs(y)<=13)&(z>=6.5)&(z<=23.5)
sw=(abs(x-80)<=5.25)&(abs(y)<=3)&(z>=8.3)&(z<=13.55)
check('battery shell',s,bat);check('battery chassis',ch,bat)
check('switch shell',s,sw);check('switch chassis',ch,sw)
for f in sorted(d.F.glob('*.stl')):
 if '-assembly' in f.stem:continue
 r=vtk.vtkSTLReader();r.SetFileName(str(f));r.Update();p=r.GetOutput()
 ff=vtk_to_numpy(p.GetPolys().GetConnectivityArray()).reshape(-1,3)
 e=np.sort(ff[:,[[0,1],[1,2],[2,0]]].reshape(-1,2),axis=1);_,ct=np.unique(e,axis=0,return_counts=True)
 con=vtk.vtkPolyDataConnectivityFilter();con.SetInputData(p);con.SetExtractionModeToAllRegions();con.Update()
 print(f.name,'bad edges',int((ct!=2).sum()),'regions',con.GetNumberOfExtractedRegions(),flush=True)
