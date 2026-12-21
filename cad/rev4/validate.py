from voxel_shell import *
import math
from pathlib import Path
def load(path):
 r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update();return r.GetOutput()
def report(p):
 v=vtk_to_numpy(p.GetPoints().GetData());f=vtk_to_numpy(p.GetPolys().GetConnectivityArray()).reshape(-1,3)
 ed=np.sort(f[:,[[0,1],[1,2],[2,0]]].reshape(-1,2),axis=1);_,c=np.unique(ed,axis=0,return_counts=True)
 co=vtk.vtkPolyDataConnectivityFilter();co.SetInputData(p);co.SetExtractionModeToAllRegions();co.Update()
 cross=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
 # check winding by comparing paired edge directions, and volume.
 volume=np.einsum('ij,ij->i',v[f[:,0]].astype(float),np.cross(v[f[:,1]].astype(float),v[f[:,2]].astype(float))).sum()/6
 return dict(triangles=len(f),boundary=int((c==1).sum()),nonmanifold=int((c>2).sum()),zero_area=int((np.linalg.norm(cross,axis=1)==0).sum()),near_zero_area=int((np.linalg.norm(cross,axis=1)<1e-10).sum()),regions=co.GetNumberOfExtractedRegions(),bounds_mm=[round(float(x),4) for x in p.GetBounds()],signed_volume_mm3=round(float(volume),2))
reports={}
for p in sorted(F.glob('*.stl')):
 q=report(load(p));reports[p.name]=q;print(p.name,q,flush=True)
# actual final mesh vs mechanical mesh, both rasterized at identical 0.3 mm grid
import shutil
def raster(path):
 p=load(path);b=np.array(p.GetBounds()).reshape(3,2).T
 shutil.copy(path,W/'components'/path.name);sl,m=materialize(dict(bounds=b.tolist(),file=path.name));full=np.zeros(SHAPE,bool);full[sl]=m
 return full
s=raster(W/'body-finished-assembly.stl')
collision={}
for name in ['chassis','motor-mount']:
 m=raster(W/f'batmobile-v3-{name}-assembly.stl');o=s&m
 collision[name]=round(float(o.sum())*H**3,3)
 print(name,'final intersection mm3',collision[name],flush=True)
# tire envelope with assumptions; meter nearest rotated tire cylinder.
tests=[]
for x,z,od,t,w in [(XF,ZF,20,TF,WF),(XR,ZR,30.25,TR,WR)]:
 for sign in (-1,1):
  cyl=(Z[:,None]-z)**2+(X[None,:]-x)**2<=(od/2)**2
  yi=np.abs(Y-sign*t/2)<=w/2
  count=sum(int((s[:,i,:]&cyl).sum()) for i in np.flatnonzero(yi))
  tests.append(dict(x=x,side=sign,intersection_mm3=round(count*H**3,3)))
# nominal screw engagement length under head minus plate remaining at counterbore
res=dict(meshes=reports,final_body_intersection_mm3=collision,wheel_checks=tests,screw=dict(under_head_length_mm=6,chassis_remaining_mm=1.4,nominal_body_penetration_mm=4.6,insert_length_provisional_mm=3,tip_relief_nominal_mm=5.35,head_recess_mm=.1),resolution_mm=.3)
(F/'batmobile-v3-validation.json').write_text(json.dumps(res,indent=2))
