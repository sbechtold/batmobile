"""Hook retainers for the direct M2 chassis. All dimensions in mm."""
from pathlib import Path
import cadquery as cq
import vtk

OUT = Path('print/snap')
OUT.mkdir(exist_ok=True,parents=True)
# station X, shaft Z, mount |Y|, pad height, axle length
stations=[(-72.12,13,13.2,10.8,76),(66.88,15.125,15,7.8,86)]
WIDTH=5.2
JOURNAL=3.6
GROOVE=5.60
SCREW=4.1
LOCK=3.848390243295

def box(x,y,z,w,d,h):
    return cq.Solid.makeBox(w,d,h,(x-w/2,y-d/2,z))
def pin(x,y,z,r,h,d=(0,0,1)):
    return cq.Solid.makeCylinder(r,h,(x,y,z),d)
def bore(x,y,z):
    return pin(x,y-3,z,2,6,(0,1,0))
def read(file):
    return cq.importers.importStep(str(file)).val()
def save(obj,name):
    assert obj.isValid() and len(obj.Solids())==1
    assert abs(obj.BoundingBox().zmin-(3 if name=="chassis" else 0))<.0001
    for ext in ['step','stl']:
        path = OUT/(name+'.'+ext)
        cq.exporters.export(obj,str(path),tolerance=.006,angularTolerance=.06)
        if ext=='step':
            model = cq.importers.importStep(str(path))
            assert model.val().isValid() and len(model.solids().vals())==1
    reader = vtk.vtkSTLReader()
    reader.SetFileName(str(path))
    reader.Update()
    edges = vtk.vtkFeatureEdges()
    edges.SetInputConnection(reader.GetOutputPort())
    edges.FeatureEdgesOff()
    edges.ManifoldEdgesOff()
    edges.BoundaryEdgesOn()
    edges.NonManifoldEdgesOn()
    edges.Update()
    assert edges.GetOutput().GetNumberOfCells()==0
    conn = vtk.vtkPolyDataConnectivityFilter()
    conn.SetInputConnection(reader.GetOutputPort())
    conn.SetExtractionModeToAllRegions()
    conn.Update()
    assert conn.GetNumberOfExtractedRegions()==1
    print(name, 'closed STEP and STL', reader.GetOutput().GetBounds(),flush=True)


Y=-4.801609756705
XS=(-62.85,-52.15)
W=3.6
SY=-10.35

def profile(x,pts):
    return cq.Workplane('YZ',origin=(x-W/2,0,0)).polyline(pts).close().extrude(W).val()

def journal(x):
    return pin(x-3,Y,13,2.05,6,(1,0,0))

def tower(x,s):
    post=profile(x,[(-12.8,5),(-1.7,5),(-1.7,8.85),(-1.05,8.85),
                    (-1.05,14.35),(-1.45,14.75),(-12.8,14.75)])
    cheek=box(x+s*1.95,Y,5,.7,5,6.35)
    return post.fuse(cheek).cut(journal(x)).cut(box(x,Y,13,5,4.1,4)).cut(pin(x,SY,9.75,.825,6)).clean()

def retainer():
    body=profile(0,[(-12.8,14.75),(-1.14,14.75),(-.78,14.39),(-.78,8.62),
        (-1.38,8.62),(-1.38,8.32),(-.66,7.45),(.27,7.45),(.27,16.1),
        (-.38,16.75),(-12.8,16.75)])
    return body.cut(journal(0)).cut(pin(0,SY,14,1.15,4))

def install(cap,x):
    return cap.translate((0,0,-W/2)).rotate((0,0,0),(0,1,0),-90).translate((x,0,0))

if __name__=='__main__':
    plate=read('print/split/chassis.step')
    plate=plate.cut(box(-57.46,-4.8,6.5,17.32,18.8,20)).cut(box(-66.3,.4,6.5,.7,8.4,20))
    plate=plate.cut(pin(-72.12,1.2,13,7.2,5.4,(0,1,0)))
    for x,s in zip(XS,[1,-1]):
        plate=plate.fuse(tower(x,s))
    plate=plate.clean()
    save(retainer().rotate((0,0,0),(0,1,0),90).translate((0,0,W/2)),'compound-cap-x2')
    save(plate.intersect(box(-64,0,2,36,36,30)).translate((0,0,-3)),'test-mount-x1')
    save(plate,'chassis')
