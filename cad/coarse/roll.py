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
gear=load(D/'bi-cone-9T.stl',(0,10.5,0),90)
r=vtk.vtkTransform()
r.Translate(3.65,0,0)
r.RotateY(90)
f=vtk.vtkTransformPolyDataFilter()
f.SetTransform(r)
f.SetInputData(load(D/'compound-5T.stl',(0,0,0)))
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
    b.RotateY(-angle*5/9+phase)
    c.Update()
    return int(c.GetNumberOfContacts()>0)
for dy in [-.2,-.1,0,.1,.2]:
    for phase in [0,-6,6]:
        h=[i for i in range(144) if overlaps(i/2,dy,phase)]
        print('Axial shift',dy,'output offset',phase,'intersections',len(h),'/144',flush=True)
        assert len(h)==(144 if phase else 0)
