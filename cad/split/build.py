"""Split journal supports for the direct M2 chassis. All dimensions in mm."""
from pathlib import Path
import cadquery as cq
import vtk

OUT = Path('print/split')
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

def build():
    plate=read('print/direct-m2/Batmobile-Chassis-M2.step')
    cap=box(0,0,0,12,WIDTH,4).cut(bore(0,0,0))
    for dx in (-SCREW,SCREW):
        cap=cap.cut(pin(dx,0,-.1,1.15,4.2))
    # Stand the cap on an axial end so the arch needs no supports.
    save(cap.rotate((0,0,0),(1,0,0),90).translate((0,0,WIDTH/2)),'bearing-cap-x4')
    for x,z,cy,pad,L in stations:
        front=x<0
        name=('front' if front else 'rear')+f'-axle-{L}-x1'
        shaft=read('print/hex-b/'+name+'.step')
        for s in [-1,1]:
            y=s*cy
            # Remove only the old tower above the original foot.
            plate=plate.cut(box(x,s*(11 if front else 15),pad,12,8,15))
            # Blend into the pad below its original curved bearing floor.
            start=pad-(.8 if front else .1)
            plate=plate.fuse(box(x,y,start,12,WIDTH,z-start)).clean()
            plate=plate.cut(bore(x,y,z))
            for dx in [-SCREW,SCREW]:
                plate=plate.cut(pin(x+dx,y,z-5,.825,5.1))
            start=L/2+y-GROOVE/2
            def rod(r):
                return pin(start,0,2,r,GROOVE,(1,0,0))
            shaft=shaft.cut(rod(3).cut(rod(JOURNAL/2)))
        if front:
            # A blind clearance seat for the tip of the threaded hub screw.
            shaft=shaft.cut(pin(L/2+LOCK,0,2.9,1.125,1.2))
        save(shaft.clean(),name)
    save(plate.clean(),'chassis')
    # Cut a single front seat out of the actual plate for a low-cost trial.
    sample=plate.intersect(box(-72.12,13.2,5,16,5.4,9))
    save(sample.translate((72.12,-13.2,-5)),"test-seat-x1")
if __name__=='__main__':
    build()
