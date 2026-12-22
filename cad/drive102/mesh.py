"""Sample meshing of the print STLs over one complete repeating tooth pitch."""
import vtk,sys
from pathlib import Path
D=Path("build/m102")
def load(path,xyz,angle=0):
    r=vtk.vtkSTLReader()
    r.SetFileName(str(path))
    r.Update()
    t=vtk.vtkTransform()
    t.Translate(*xyz)
    t.RotateX(angle)
    f=vtk.vtkTransformPolyDataFilter()
    f.SetInputConnection(r.GetOutputPort())
    f.SetTransform(t)
    f.Update()
    return f.GetOutput()
gear=load(D/'V102-axle-14T.stl',(0,10.5,0),90)
r=vtk.vtkTransform()
r.Translate(3.35,0,0)
r.RotateY(90)
f=vtk.vtkTransformPolyDataFilter()
f.SetTransform(r)
f.SetInputData(load(D/"V102-compound-7T.stl",(0,0,0)))
f.Update()
obj=f.GetOutput()
a,b=vtk.vtkTransform(),vtk.vtkTransform()
c=vtk.vtkCollisionDetectionFilter()
for i,(mesh,tr) in enumerate([(obj,a),(gear,b)]):
    c.SetInputData(i,mesh)
    c.SetTransform(i,tr)
c.SetCollisionModeToFirstContact()
c.SetNumberOfCellsPerNode(2)
def overlaps(angle,dy,phase):
    a.Identity()
    a.Translate(dx,0,dz);a.RotateX(angle)
    b.Identity()
    b.Translate(0,dy,0)
    b.RotateY(-angle*7/14+phase)
    c.Update()
    return int(c.GetNumberOfContacts()>0)
dz=0
for dx in [0,.0625,.125,.1875,.25]:
 for dy in [-.2,-.1,0,.1,.2]:
  counts=[sum(overlaps(i*360/(7*104),dy,p) for i in range(104)) for p in (0,-6,6)]
  print(dx,dy,counts,flush=True)
  assert counts==[0,104,104]
dx=.125
assert not any(overlaps(i*.5,0,0) for i in range(1440))
print('Two full compound revolutions clear at center, 1440 steps',flush=True)
