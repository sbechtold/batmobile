"""Rear-drive fit candidate. Assembly coordinates use Z3 as the underside."""
from pathlib import Path
import numpy as np, vtk, manifold3d as m
from vtk.util.numpy_support import vtk_to_numpy,numpy_to_vtk,numpy_to_vtkIdTypeArray
from scipy.interpolate import CubicSpline
D=Path('build/m95')
M=m.Manifold
def box(l,r,w,t):
 return M.cube((r-l,2*w,t+1)).translate((l,-w,-1))
def ramp(t):
 t=t.clip(0,1)
 return t*t*(3-2*t)
r=vtk.vtkSTLReader()
r.SetFileName('build/m91/Batmobile-V91-exterior-proof.stl')
r.Update()
mesh=r.GetOutput()
v=vtk_to_numpy(mesh.GetPoints().GetData()).astype(float)
f=vtk_to_numpy(mesh.GetPolys().GetConnectivityArray()).reshape(-1,3)
x,y,z=v.T
z+=3
body=M(m.Mesh64(v,f.astype('uint64')))
print('V91 source',body.status())
# Nominal 0.28 radial plate clearance. Keep the front notch clear of the turbine.
a=[(-87,13),(-89,16),(-99.5,19),(-99.5,27.5),(-91,27.5),(-86,20),(-55,20),(-48,25),(51,25),(56,23),(80,23),(86,28),(94.45,28),(94.45,18),(91.25,13)]
plate=m.CrossSection([(a+[(i,-j) for i,j in a[::-1]])[::-1]]).offset(.28,m.JoinType.Round,quality=48)
assert plate.area()>8000
tools=[plate.extrude(7.5).translate((0,0,-1)),box(-79.5,-54,16.8,20),box(-84,-75,13,10),box(-54.5,1,21.35,27.1),box(0,41,24,28.3),box(40,77,19.5,22.5)]
def tunnel(a,b,r):
 return M.cylinder(b-a,r,quality=128).rotate((0,90,0)).translate((a,3,24.125))+box(a,b,r+3,24.125)
tools.extend([tunnel(5.6,40.4,12.65),tunnel(5.15,14.4,15.45),tunnel(29.15,38.4,15.45)^box(29,39,19,36.35),box(39.5,56,11,32.1)])
for x in [-95,91]:
 for y in [-23,23]:
  for rad,top in [(1.63,9.95),(1.195,12.18)]:
   tools.append(M.cylinder(top,rad,quality=96).translate((x,y,0)))
# Work on positive Y, reflecting the wider motor side for equal wall allowance.
half=M.batch_boolean([body]+tools,m.OpType.Subtract).trim_by_plane((0,1,0),0)
print('result',half.status(),half.num_tri())
print('regions',[(part.num_tri(),round(part.volume(),5)) for part in half.decompose()][:15])
assert len(half.decompose())==1
mesh=half.to_mesh64()
v=mesh.vert_properties.copy()
f=mesh.tri_verts.astype(np.int64)
v[:,2]=np.maximum(v[:,2]-3,0)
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
out.SetFileName(str(D/'Batmobile-V95-shell.stl'))
out.Write()
