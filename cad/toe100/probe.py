"""Compare a 0.4 mm added toe to the stock 14T. No changes to either part."""
from pathlib import Path
import numpy as np,vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
def poly(rows,n):
 pts=[]
 for z,r,t,a,b in rows:
  v=np.r_[np.linspace(-b,b,5),np.linspace(a,360/n-a,8)]
  u=np.deg2rad(v[None,:]+np.arange(n)[:,None]*360/n)
  rad=np.r_[[t]*5,[r]*8]
  x,y=(rad*np.cos(u)).ravel(),(rad*np.sin(u)).ravel()
  pts.append(np.array([x,y,x*0+z]).T)
 N=len(x);h=len(rows)
 f=[]
 for j in range(h-1):
  for k in range(N):
   i=j*N+k;l=j*N+(k+1)%N
   f.extend([[i,l,i+N],[l,l+N,i+N]])
 for k in range(N):
  l=(k+1)%N
  f.extend([[N*h,l,k],[N*h+1,(h-1)*N+k,(h-1)*N+l]])
 v=np.vstack(pts+[[[0,0,rows[0][0]],[0,0,rows[-1][0]]]])
 d=vtk.vtkPolyData();p=vtk.vtkPoints();p.SetData(numpy_to_vtk(np.ascontiguousarray(v),deep=True));d.SetPoints(p)
 c=vtk.vtkCellArray();c.SetData(3,numpy_to_vtkIdTypeArray(np.array(f).ravel(),deep=True));d.SetPolys(c)
 return d
r=vtk.vtkSTLReader()
r.SetFileName('build/m99/V99-axle-14T.stl')
r.Update()
a,b=vtk.vtkTransform(),vtk.vtkTransform()
def contacts(angle,dx,dy,phase):
 a.Identity();a.Translate(dx,0,0);a.RotateX(angle);a.RotateY(90);a.RotateZ(90/7)
 b.Identity();b.Translate(0,10.5+dy,0);b.RotateY(-angle/2+phase);b.RotateX(90)
 c.Update()
 return int(c.GetNumberOfContacts()>0)
for radius in [2.03,2.345,2.5,2.6,2.7]:
 c=vtk.vtkCollisionDetectionFilter()
 c.SetInputData(0,poly([(3.55,1.7,radius,14,9.4),(3.95,1.75,2.345,14,9.4)],7))
 c.SetInputData(1,r.GetOutput())
 c.SetTransform(0,a);c.SetTransform(1,b)
 c.SetCollisionModeToFirstContact()
 for dx,dy in [(.125,0),(0,-.2),(-.2,-.37),(.25,.2)]:
  print(radius,dx,dy,[sum(contacts(i/2,dx,dy,p) for i in range(1440)) for p in [0,4,6]],flush=True)
