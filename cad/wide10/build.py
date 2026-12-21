"""Matched 10:18 bevels. Coordinates in mm, tooth angles in degrees."""
from pathlib import Path
import math
import cadquery as cq
import vtk
D=Path('print/wide10')
D.mkdir(exist_ok=True)
X=-72.12
Y=-4.801609756705
# Axial station, root and crest radii, root and crest half angles.
PIN=[(3.95,1.66,2.40,7.8,6.75),(4.65,1.81,2.95,7.7,5.8),(5.40,2.12,3.90,8.6,4.5)]
RING=[(2.10,3.10,4.28,4.7,3.8),(3.16,4.43,6.32,4.9,3.0),(5.7,3.19,4.1,4.8,4.0)]
def teeth(rows,n,phase):
    w=cq.Workplane('XY')
    prev=0
    for z,root,tip,a,b in rows:
        pts=[]
        def point(r,u):
            t=math.radians(phase+k*360/n+u)
            pts.append((r*math.cos(t),r*math.sin(t)))
        for k in range(n):
            point(root,-a)
            for j in range(5):
                point(tip,-b+j*b/2)
            for j in range(7):
                point(root,a+j*(360/n-2*a)/7)
        w=w.workplane(offset=z-prev).polyline(pts).close()
        prev=z
    return w.loft(ruled=True)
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

FIT=4.30
def save(part,name,printpart):
    assert part.val().isValid() and len(part.solids().vals())==1
    path=D/(name+'.step')
    cq.exporters.export(part,str(path))
    saved=cq.importers.importStep(str(path))
    assert saved.val().isValid() and len(saved.solids().vals())==1
    assert abs(saved.val().Volume()-part.val().Volume())<.001
    path=path.with_suffix('.stl')
    cq.exporters.export(printpart,str(path),tolerance=.006,angularTolerance=.05)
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
def build():
    old=cq.importers.importStep('cad/rev5/out/front-drive-compound-gear-test.step')
    body=old.cut(cq.Workplane('XY').box(12,18,18).translate((X+5.4-6,Y,10)))
    pin=teeth(PIN,10,0).rotate((0,0,0),(0,1,0),90).translate((X,Y,10))
    part=body.union(pin).clean()
    save(part,'compound-wide-10T',part.translate((-X-3.95,-Y,-10)).rotate((0,0,0),(0,1,0),-90))
    # Retain the original Hex B set screw and flat-down hub.
    rows=[(10.5-y,*s) for y,*s in RING[::-1]]
    gear=teeth(rows,18,0)
    hub=cq.Workplane('XZ').polyline([(0,0),(4.35,0),(4.35,3.35),(3.1,4.8),(0,4.8)]).close().revolve()
    gear=gear.union(hub).cut(socket(0,8.40,True))
    gear=gear.cut(cq.Solid.makeCylinder(.825,3,(0,1.8,1.85),(0,1,0))).clean()
    save(gear,'bi-cone-wide-18T',gear)
if __name__=='__main__':
    build()
