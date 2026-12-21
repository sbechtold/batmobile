"""Sample meshing of the print STLs over one complete repeating tooth pitch."""
from build import *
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
f.SetInputData(load(D/'compound-wide-10T.stl',(0,0,0)))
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
    a.RotateX(angle)
    b.Identity()
    b.Translate(0,dy,0)
    b.RotateY(-angle*10/18+phase)
    c.Update()
    return int(c.GetNumberOfContacts()>0)
for dy in [-.2,-.1,0,.1,.2]:
    for phase in [0,-4,4]:
        h=[i for i in range(72) if overlaps(i/2,dy,phase)]
        print('Axial shift',dy,'output offset',phase,'intersections',len(h),'/72',flush=True)
        assert len(h)==(72 if phase else 0)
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
