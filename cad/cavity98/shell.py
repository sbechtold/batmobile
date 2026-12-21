import manifold3d as m,numpy as np,vtk
from pathlib import Path
from vtk.util.numpy_support import vtk_to_numpy,numpy_to_vtk,numpy_to_vtkIdTypeArray
D=Path('build/m98')
M=m.Manifold
r=vtk.vtkSTLReader()
r.SetFileName('v97/Batmobile-V95-shell.stl')
r.Update()
mesh=r.GetOutput()
v=vtk_to_numpy(mesh.GetPoints().GetData()).astype(float)
f=vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape(-1,3).astype('uint64')
body=M(m.Mesh64(v,f))
assert body.status()==m.Error.NoError
def box(x0,x1,w,z0,z1):
 return M.cube((x1-x0,w*2,z1-z0)).translate((x0,-w,z0))
air=max((box(-90,-54.5,24,3.5,35)-body).decompose(),key=lambda a:a.volume())
# Plug only interior air. Preserve wheel tunnels and the complete plate seat.
plug=(air ^ box(-90,-54.5,21.1,3.5,35))-box(-76.32,-67.92,22,0,13.3)
# Form the front ramp and symmetric shoulders with four planar cuts.
vault=box(-85,-54.5,16.8,3.5,float(np.float32(24.1)))
for normal,h in [((0,1,-1),-30.2),((0,-1,-1),-30.2),((1,0,-1),-93.6),((2,0,-1),-173.5)]:
 vault=vault.trim_by_plane(normal,h/np.linalg.norm(normal))
# Recess for second strap, copied around Y0 for symmetry.
def arch(y):
 return M.cylinder(9.5,15.78,quality=160).rotate((0,90,0)).translate((29.01,y,19.125))
relief=arch(3)+arch(-3)
shape=(body+plug)-vault-relief
print('input, output, net cc',body.volume()/1000,shape.volume()/1000,(shape.volume()-body.volume())/1000)
print('components',[(a.num_tri(),a.volume()) for a in shape.decompose()][:8])
half=shape.trim_by_plane((0,1,0),0)

mesh=half.to_mesh64()
v=mesh.vert_properties.copy()
f=mesh.tri_verts.astype(np.int64)
v[:,2]=np.maximum(v[:,2],0)
v[abs(v[:,1])<1e-7,1]=0
f=f[~(v[f,1]==0).all(1)]
out=v[:,1]!=0
idx=np.arange(len(v))
idx[out]=np.arange(out.sum())+len(v)
p=np.vstack([v,v[out]*[1,-1,1]]).astype('f')
f=np.vstack([f,idx[f[:,::-1]]])
mesh=vtk.vtkPolyData()
points=vtk.vtkPoints()
points.SetData(numpy_to_vtk(p,deep=True))
mesh.SetPoints(points)
cells=vtk.vtkCellArray()
cells.SetData(3,numpy_to_vtkIdTypeArray(f.ravel(),deep=True))
mesh.SetPolys(cells)
out=vtk.vtkSTLWriter()
out.SetInputData(mesh)
out.SetFileTypeToBinary()
out.SetFileName(str(D/'Batmobile-V98-shell.stl'))
out.Write()
