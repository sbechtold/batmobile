import vtk
from base import *
from manifold3d import Manifold as M,CrossSection as C,OpType
def union(*items):return M.batch_boolean(items,OpType.Add)
def cyl(a,b,r,y,z,r2=-1,n=96):
 return M.cylinder(b-a,r,r2,n).rotate((0,90,0)).translate((a,y,z))
def turn(points,y,z):
 return C([points]).revolve(128).rotate((0,90,0)).translate((0,y,z))
def vents(fun,x0,ylo,yhi,width,sag,deep,shallow):
 # Sweep a sloping blind cutter along an arc following the local skin.
 y=np.linspace(ylo,yhi,36)
 c=x0+sag*((y-ylo)/(yhi-ylo))**2
 x=c[:,None]+np.array([-1,1,1,-1])[None,:]*width/2
 yy=np.broadcast_to(y[:,None],x.shape)
 h=fun(x,yy)+np.array([-shallow,-deep,4,4])
 p=np.stack((x,yy,h),axis=-1).reshape(-1,3)
 f=[]
 for k in range(len(y)-1):
  for j in range(4):
   a=4*k+j;b=4*k+(j+1)%4
   f.extend([(a,a+4,b),(b,a+4,b+4)])
 i=4*(len(y)-1)
 f.extend([(0,1,2),(0,2,3),(i,i+2,i+1),(i,i+3,i+2)])
 tool=M(m.Mesh64(p,np.array(f,'uint64')))
 assert tool.volume()>0
 return tool
def engine():
 z=17.9
 # Continuous disk and collar behind the blades, plus a rounded central spinner.
 back=turn([(0,-88.95),(8.9,-88.95),(9.04,-90.38),(9.28,-90.68),(9.92,-90.68),(10.24,-90.36),(10.56,-89.75),(11.9,-89.4),(12.66,-88.2),(12.66,-83.5),(0,-83.5)],0,z)
 hub=turn([(0,-103.4),(1.05,-103.26),(2.0,-102.86),(2.8,-102.22),(3.47,-101.24),(3.84,-100.0),(4.12,-94),(4.25,-93.2),(4.65,-92.8),(5.37,-92.8),(5.66,-92.48),(5.66,-88.6),(0,-88.6)],0,z)
 blade=C([[(5.39,-.23),(9.24,-.36),(9.24,.36),(5.39,.23)]]).extrude(1.46)
 return union(back,hub,*[blade.rotate((0,0,360*(i+.5)/28)).rotate((0,-90,0)).translate((-88.69,0,z)) for i in range(28)])
def rear():
 # Fluted nozzle, throat and concentric collar
 z=11.45
 bell=turn([(0,90.6),(8,90.6),(9.38,93.1),(9.38,94.2),(8.92,94.6),(8.53,94.6),(5.76,102.72),(5.76,103.05),(5.34,103.05),(5.34,104.7),(5.13,104.94),(4.35,104.94),(4.04,104.63),(4.04,97),(3.64,96.55),(0,96.55)],0,z)
 flutes=[M.cylinder(9.38,.43,.28,16).rotate((0,-19,0)).translate((8.46,0,94.39)).rotate((0,0,i*15)).rotate((0,90,0)).translate((0,0,z)) for i in range(24)]
 return union(bell,*flutes)
def lamp(y,z,r,x):
 return turn([(0,101),(r,101),(r,x-.27),(r-.22,x),(r-.56,x),(r-.65,x-.13),(r-.65,x-.68),(r-.91,x-.68),(r-.91,x-.16),(r-1.08,x+.04),(0,x+.22)],y,z)
def tube(y,z):
 return turn([(0,94.5),(2.45,94.5),(2.45,98.1),(2.14,98.38),(2,98.38),(2,100.95),(1.85,101.16),(1.29,101.16),(1.13,100.92),(1.13,98.04),(0,98.04)],y,z)
data=np.load('base.npz')
body=M(m.Mesh64(data['p'],data['f']))
cuts=[vents(hood,-84.05+i*2.65,4.2,14.8,1.23,-1.68,1.24,.82) for i in range(2)]
cuts.extend(vents(deck,70.45+2.27*i,2.34,15.15-.54*i,1.36,.54,1.58,.32) for i in range(6))
cuts.extend([cyl(-110,-85.5,10.85,0,17.9),cyl(91.72,110,9.62,0,11.45),M.cube((15,19,7.9)).translate((96.8,12,1.0)),M.cube((10,12,16.4)).translate((104.74,33.2,.7))])
mount=M.cube((3.45,18.53,7.31)).translate((93.96,12.24,1.28))
parts=[engine(),rear(),mount,tube(17.05,4.96),tube(26.97,4.96),lamp(39.15,4.56,3.12,108.95),lamp(39.15,12.33,3.86,109.4)]
# Work on positive Y only. Remove the center cap before reflecting the triangles.
body=M.batch_boolean([body]+cuts,OpType.Subtract)
print('cut',body.status(),body.num_tri(),flush=True)
half=union(body,union(*parts).trim_by_plane((0,1,0),0)).simplify(.0065).trim_by_plane((0,1,0),.006)
print('union',half.status(),half.num_tri(),flush=True)
mesh=half.to_mesh64()
v=mesh.vert_properties.copy()
f=mesh.tri_verts.astype(np.int64)
v[:,2]=np.maximum(v[:,2],0)
v[abs(v[:,1]-.006)<1e-7,1]=0
f=f[~(v[f,1]==0).all(1)]
out=v[:,1]!=0
idx=np.arange(len(v))
idx[out]=np.arange(out.sum())+len(v)
p=np.vstack([v,v[out]*[1,-1,1]]).astype('f')
f=np.vstack([f,idx[f[:,::-1]]])
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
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
out.SetFileName('Batmobile-V90-exterior-proof.stl')
out.Write()
