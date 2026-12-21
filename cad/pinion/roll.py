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
gear=load('print/hex-b/front-bicone-x1.stl',(0,10.5,0),90)
for name,path in [('old','print/base/front-drive-compound-gear-test.stl'),('new',D/'compound-gear-10T.stl')]:
    tr=vtk.vtkTransform()
    tr.Translate(3.8076403944 if name=="old" else 3.65,0,-.104026 if name=="old" else 0)
    tr.RotateY(90)
    f=vtk.vtkTransformPolyDataFilter()
    f.SetTransform(tr)
    f.SetInputData(load(path,(0,0,0)))
    f.Update()
    obj=f.GetOutput()
    print(name,obj.GetBounds(),flush=True)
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
    for dy in [0,-.10,.10,-.15,-.20,.20]:
        hits=sum(overlaps(i*.5,dy,0) for i in range(72))
        if name=="new": assert hits==0
        print(name,'axial offset',dy,'mm, interference samples',hits,'/72',flush=True)
    for dy in [0,.2]:
        print(name,'blocking at 5 degrees output offset',dy,sum(overlaps(i*.5,dy,5) for i in range(72)),'/72',flush=True)
    if name=="new":
        for phase in (-5,5):
            for dy in (-.2,0,.2):
                count=sum(overlaps(i*.5,dy,phase) for i in range(72))
                print('Output offset',phase,'degrees, axial shift',dy,'mm, blocked',count,'/72')
                assert count==72
