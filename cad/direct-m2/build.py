"""Convert only the eight V30 strap seats to blind M2 pilots, in mm."""
from pathlib import Path
import math
import cadquery as cq
import vtk

source = Path("build/m30/Batmobile-V30-chassis.step")
out = Path("build/direct-m2")
out.mkdir(parents=True, exist_ok=True)
base = cq.importers.importStep(str(source)).val()
mounts = [(x,y,20.5) for x in (-39,-15) for y in (-14,20)]
mounts += [(x,y,15) for x in (6,38) for y in (-17.1,17.1)]
depth = 4.6
radius = 1.65/2

def cylinder(x,y,z,r,h):
    return cq.Solid.makeCylinder(r,h,(x,y,z))

# Overlap the column wall and floor to avoid coincident seams.
plugs = [cylinder(x,y,z-depth-.1,1.7,depth+.1) for x,y,z in mounts]
cuts = [cylinder(x,y,z-depth,radius,depth+.2) for x,y,z in mounts]
part = base.fuse(*plugs).cut(*cuts).clean()
assert part.isValid() and len(part.Solids()) == 1
# Verify the exact volume added at each original stepped pocket.
delta = part.cut(base)
expected = math.pi*(1.6**2*3.25+1.15**2*1.35-radius**2*depth)
assert len(delta.Solids()) == 8
assert base.cut(part).Volume() < 1e-5
for x,y,z in mounts:
    patch, = [s for s in delta.Solids() if math.hypot(s.Center().x-x,s.Center().y-y)<1e-5]
    assert abs(patch.Volume()-expected)<1e-5
    assert patch.cut(cylinder(x,y,z-depth,1.6,depth)).Volume()<1e-5
    assert part.intersect(cylinder(x,y,z-depth,radius,depth)).Volume()<1e-5

def check_bores(s):
    holes = set()
    for f in s.Faces():
        if f.geomType() == 'CYLINDER':
            b = f.BoundingBox()
            holes.add(tuple(round(n,4) for n in (b.center.x,b.center.y,b.xlen,b.zmin,b.zmax)))
    for x,y,z in mounts:
        assert (x,y,1.65,z-depth,z) in holes
    for x in (-95,91):
        for y in (-23,23):
            assert (x,y,4.3,3,5.1) in holes and (x,y,2.3,5.1,6.5) in holes
    assert sum(h[2]==1.65 for h in holes)==14

check_bores(part)
step = out/'Batmobile-Chassis-M2.step'
stl = step.with_suffix('.stl')
cq.exporters.export(part,str(step))
saved = cq.importers.importStep(str(step)).val()
assert saved.isValid() and len(saved.Solids()) == 1
check_bores(saved)
cq.exporters.export(part,str(stl),tolerance=.01,angularTolerance=.06)
reader = vtk.vtkSTLReader()
reader.SetFileName(str(stl))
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
print('Eight pockets converted, no original material removed. STEP and STL passed.')
