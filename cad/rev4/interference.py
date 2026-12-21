from voxel_shell import *
from pathlib import Path
a=np.load(W/'shell-cleared.npz');s=a['shell']
def read_mask(path):
 r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update();p=r.GetOutput();b=np.array(p.GetBounds()).reshape(3,2).T
 f=W/'components'/path.name
 import shutil
 shutil.copy(path,f)
 sl,m=materialize(dict(bounds=b.tolist(),file=f.name));full=np.zeros_like(s);full[sl]=m
 return full
for name in ['chassis','motor-mount']:
 path=W/f'batmobile-v3-{name}-assembly.stl'
 m=read_mask(path); overlap=s&m;print(name,'overlap mm3',overlap.sum()*H**3)
 labels,n=ndi.label(overlap);c=np.bincount(labels.ravel());objects=ndi.find_objects(labels);big=sorted([(int(v),i) for i,v in enumerate(c) if i and v],reverse=True)[:12]
 for v,i in big:
  bb=objects[i-1]; print(v, [ (round(float(ORIGIN[j]+b.start*H),2),round(float(ORIGIN[j]+(b.stop-1)*H),2)) for j,b in zip([2,1,0],bb)])
