"""Generate a wider 10T pinion in the original compound STEP coordinates."""
from pathlib import Path
import math
import cadquery as cq
import vtk
X=-72.12
Y=-4.801609756705
D=Path('print/pinion')
D.mkdir(exist_ok=True)
# Positions from axle axis, tip radius. Relieve tips near the cone root.
SECTIONS=[(3.65,2.13),(4.65,2.755),(5.4,3.70)]
def profile(x,tip):
    pts=[]
    root=max(1.63,x*2.25/5.4)
    flank=[(root,8.9),(.50*x,8.8),(.535*x,7.85),(.555*x,7.25),(.57*x,6.6),(tip,3.85)]
    for i in range(10):
        for r,a in [(r,-a) for r,a in flank]+[(tip,0)]+flank[::-1]+[(root,14),(root,18),(root,22)]:
            t=math.radians(i*36+a)
            pts.append((r*math.cos(t),r*math.sin(t)))
    return pts

def build():
    old=cq.importers.importStep('cad/rev5/out/front-drive-compound-gear-test.step')
    body=old.cut(cq.Workplane('XY').box(12,18,18).translate((X+5.4-6,Y,10)))
    w=cq.Workplane('XY')
    prev=0
    for x,tip in SECTIONS:
        w=w.workplane(offset=x-prev).polyline(profile(x,tip)).close()
        prev=x
    pin=w.loft(ruled=True).rotate((0,0,0),(0,1,0),90).translate((X,Y,10))
    part=body.union(pin).clean()
    assert part.val().isValid() and len(part.solids().vals())==1
    path=D/'compound-gear-10T.step'
    cq.exporters.export(part,str(path))
    saved=cq.importers.importStep(str(path))
    assert saved.val().isValid() and len(saved.solids().vals())==1
    assert abs(saved.val().Volume()-part.val().Volume())<.001
    path=path.with_suffix('.stl')
    cq.exporters.export(part.translate((-X-3.65,-Y,-10)).rotate((0,0,0),(0,1,0),-90),str(path),tolerance=.006,angularTolerance=.05)
    reader=vtk.vtkSTLReader()
    reader.SetFileName(str(path))
    reader.Update()
    edges=vtk.vtkFeatureEdges()
    edges.SetInputConnection(reader.GetOutputPort())
    edges.FeatureEdgesOff()
    edges.ManifoldEdgesOff()
    edges.BoundaryEdgesOn()
    edges.NonManifoldEdgesOn()
    edges.Update()
    conn=vtk.vtkPolyDataConnectivityFilter()
    conn.SetInputConnection(reader.GetOutputPort())
    conn.SetExtractionModeToAllRegions()
    conn.Update()
    print('bounds',reader.GetOutput().GetBounds(),'bad edges',edges.GetOutput().GetNumberOfCells(),'regions',conn.GetNumberOfExtractedRegions())
    assert edges.GetOutput().GetNumberOfCells()==0 and conn.GetNumberOfExtractedRegions()==1
if __name__=='__main__':
    build()
