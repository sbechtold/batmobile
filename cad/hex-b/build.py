"""Run from root after python cad/flat29/wheels.py. Dimensions in mm."""
from pathlib import Path
import math
import cadquery as cq
import vtk

OUT = Path("print/hex-b")
OUT.mkdir(exist_ok=True, parents=True)
AF, FIT = 4., 4.30
PILOT = 1.65
H = 2.7 + 2.1 * math.cos(math.atan(1.8))
Y = .898390243295
EXT = 4.8

def cyl(r,z,h):
    return cq.Workplane('XY').workplane(offset=z).circle(r).extrude(h)

def hexagon(w,z,h):
    return cq.Workplane('XY').workplane(offset=z).polygon(6,2*w/math.sqrt(3)).extrude(h)

def socket(z,h,through):
    # 0.30 x 45 degree lead-in like the B sample. Keep wheel stop square.
    tool = hexagon(FIT,z,h)
    for face,sign in [('<Z',-1),('>Z',1)][:1+int(through)]:
        end = z if sign<0 else z+h
        t = cq.Workplane('XY').workplane(offset=end-sign*.30).polygon(6,2*FIT/math.sqrt(3))
        tip = t.workplane(offset=sign*.4).polygon(6,2*(FIT+.8)/math.sqrt(3)).loft(ruled=True)
        tool = tool.union(tip)
    return tool

def axle(length):
    a = hexagon(AF,0,length).faces('>Z or <Z').edges().chamfer(.30)
    for z in [-.1,length-5.5]:
        a = a.cut(cyl(PILOT/2,z,5.6))
    return a.rotate((0,0,0),(1,1,1),120).translate((0,0,2))

def save(obj,name):
    assert obj.val().isValid() and len(obj.solids().vals())==1
    assert abs(obj.val().BoundingBox().zmin)<.0001
    for ext in ['step','stl']:
        path = OUT/(name+'.'+ext)
        cq.exporters.export(obj.val(),str(path),tolerance=.006,angularTolerance=.06)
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

def preserve(a,b,r):
    mask = cyl(r,-1,19)
    for u,v in [(a,b),(b,a)]:
        assert sum(s.Volume() for s in u.cut(mask).cut(v).solids().vals())<.00001

for length,end in [(76,'front'),(86,'rear')]:
    save(axle(length),f'{end}-axle-{length}-x1')
for name,r,h in [('front-outer-x2',3.60,9.75),('rear-outer-x2',3.60,11.75),('gear-thrust-x1',3.35,2.94)]:
    save(cyl(r,0,h).cut(cyl(2.5,-.1,h+.2)),name)

raw = cq.importers.importStep('build/m29/rim.step')
rim = raw.union(cyl(2.93,0,16)).cut(socket(0,12,False))
rim = rim.cut(cyl(1.15,11.95,4.2)).cut(cyl(2.2,13.7,2.4)).clean()
preserve(raw,rim,2.95)
save(rim,'rim-x4')

raw = cq.importers.importStep('cad/matched23/input/gear.step')
raw = raw.translate((72.12,-Y,-10)).rotate((0,0,0),(1,0,0),-90)
blank = raw.union(cyl(2.65,0,H))
# Back hub faces away from the mating bevel. Taper leaves the teeth unchanged.
hub = cq.Workplane('XZ').polyline([(0,-EXT),(4.35,-EXT),(4.35,-1.45),(3.10,0),(0,0)]).close().revolve()
gear = blank.union(hub).cut(socket(-EXT,H+EXT,True))
pilot = cq.Solid.makeCylinder(PILOT/2,3,(0,1.8,-2.95),(0,1,0))
gear = gear.cut(pilot).clean()
preserve(raw,gear.intersect(cyl(7,0,H)),2.90)
save(gear.translate((0,0,EXT)),'front-bicone-x1')
