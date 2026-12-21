from voxel_shell import *
# Reuse reference envelope and clearance definitions.
exec((P/'reinforce_walls.py').read_text().split('# A 2.3 mm voxel-center')[0])
import shutil
path=W/'body-finished-assembly.stl'
r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update()
q=r.GetOutput();b=np.array(q.GetBounds()).reshape(3,2).T
shutil.copy(path,W/'components'/path.name)
sl,m=materialize(dict(bounds=b.tolist(),file=path.name));mesh=np.zeros(SHAPE,bool);mesh[sl]=m
# Sample internal surfaces of the actual exported mesh, relative to approved envelope exterior.
rem=permit&~mesh
inner=rem&ndi.binary_dilation(mesh,structure=ndi.generate_binary_structure(3,1))
d=dist[inner];d=d[d>0]
report=dict(samples=int(d.size),min_center_distance_mm=float(d.min()),percentiles_mm=[float(x) for x in np.percentile(d,[1,5,50,95])],below_2_mm=int((d<2).sum()),below_2_pct=float((d<2).mean()*100),grid_mm=H)
print('final exported mesh:',report)
k,j,i=np.where(inner&(dist<2)&(dist>0));print("below2 coords", list(zip(X[i].round(2),Y[j].round(2),Z[k].round(2),dist[k,j,i].round(2))))
p=W/'wall-thickness-report.json';j=json.loads(p.read_text());j['final_export_sampling']=report;p.write_text(json.dumps(j,indent=2))
