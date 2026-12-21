"""Sample meshing of the print STLs over one complete repeating tooth pitch."""
import vtk,sys
from pathlib import Path
D=Path("old/Mechanics")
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
gear=load(D/'bi-cone-wide-18T.stl',(0,10.5,0),90)
r=vtk.vtkTransform()
r.Translate(3.95,0,0)
r.RotateY(90)
f=vtk.vtkTransformPolyDataFilter()
f.SetTransform(r)
f.SetInputData(load(sys.argv[1],(0,0,0)))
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
    a.Translate(dx,0,0);a.RotateX(angle)
    b.Identity()
    b.Translate(0,dy,0)
    b.RotateY(-angle*10/18+phase)
    c.Update()
    return int(c.GetNumberOfContacts()>0)
baseline='wide-10T' in sys.argv[1]
for dx in [-.25,-.1,0,.1,.25] if baseline else [0,.0625,.125,.1875,.25]:
 for dy in [-.2,0,.2] if baseline else [-.2,-.1,0,.1,.2]:
  h=[sum(overlaps(i/2,dy,p) for i in range(72)) for p in (0,-4,4)]
  print(dx,dy,h,flush=True)
  if not baseline: assert h==[0,72,72]
dx=0
# Compare onset of flank contact at fixed nominal centers over a tooth period.
values=[]
for angle in range(36):
    lo,hi=0.,4.
    for _ in range(7):
        mid=(lo+hi)/2
        if overlaps(angle,0,mid): hi=mid
        else: lo=mid
    values.append(hi)
print('One-direction first contact, degrees',min(values),max(values))
if not baseline:
    dx=.125
    assert not any(overlaps(i*.5,0,0) for i in range(6480))
    print('9 input revolutions, 5 output revolutions, centered travel, 6480 clear')
