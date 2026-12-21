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

TOP=17.35
MID=sum(XS)/2

def cover():
    # Crossbar lies outside the complete tooth sweep. Keep the motor slot open.
    body=box(MID,-14.30,14.75,14.3,3.1,TOP-14.75)
    for x,sign in zip(XS,(-1,1)):
        arm=(cq.Workplane('YZ',origin=(x-W/2,0,0))
             .moveTo(-15.85,14.75).lineTo(-1.33,14.75)
             .radiusArc((-.78,14.20),.55)
             .lineTo(-.78,8.62).lineTo(-1.38,8.62).lineTo(-1.38,8.32)
             .lineTo(-.66,7.45).lineTo(.27,7.45).lineTo(.27,TOP)
             .lineTo(-15.85,TOP).close().extrude(W).val())
        # Extra material outside each screw, away from the rotating spur.
        ear=pin(x+sign*.4,SY,14.75,2.2,TOP-14.75)
        body=body.fuse(arm,ear).cut(journal(x)).cut(pin(x,SY,14,1.15,4))
    body=body.clean().Solids()[0]
    corners=[e for e in body.Edges() if e.BoundingBox().zlen>2.59
             and any(abs(e.Center().y-y)<.001 for y in (-15.85,-12.75))]
    return body.fillet(1.2,corners).clean()

def install(part):
    return part.rotate((0,0,0),(1,0,0),180).translate((MID,0,TOP))

def export_cover():
    save(cover().translate((-MID,0,-TOP)).rotate((0,0,0),(1,0,0),180),
         'compound-cover-x1')

if __name__=='__main__':
    plate=read('print/split/chassis.step')
    plate=plate.cut(box(-57.46,-4.8,6.5,17.32,18.8,20)).cut(box(-66.3,.4,6.5,.7,8.4,20))
    plate=plate.cut(pin(-72.12,1.2,13,7.2,5.4,(0,1,0)))
    for x,s in zip(XS,[1,-1]):
        plate=plate.fuse(tower(x,s))
    plate=plate.clean()
    export_cover()
    save(plate.intersect(box(-64,0,2,36,36,30)).translate((0,0,-3)),'test-mount-x1')
    save(plate,'chassis')
