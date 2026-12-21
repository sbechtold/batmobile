from pathlib import Path
import cadquery as cq
import vtk
from vtk.util.numpy_support import vtk_to_numpy
import numpy as np
out=Path(__file__).resolve().parent
def axle(length,D,W):
    p=(cq.Workplane('XY').rect(D,W).extrude(length)
       .union(cq.Workplane('XY').rect(W,D).extrude(length)))
    p=p.intersect(cq.Workplane('XY').circle(D/2).extrude(length)).clean()
    p=p.faces('>Z or <Z').edges().chamfer(.20)
    assert p.val().isValid()
    p=p.rotate((0,0,0),(0,0,1),45).rotate((0,0,0),(0,1,0),90)
    bb=p.val().BoundingBox()
    return p.translate((-bb.xmin,-(bb.ymin+bb.ymax)/2,-bb.zmin))
def save(p,name,count=1,step=False):
    path=out/(name+'.stl')
    cq.exporters.export(p,str(path),tolerance=.005,angularTolerance=.05)
    if step:cq.exporters.export(p,str(out/(name+'.step')))
    r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update()
    poly=r.GetOutput();f=vtk_to_numpy(poly.GetPolys().GetConnectivityArray()).reshape(-1,3)
    _,counts=np.unique(np.sort(f[:,[[0,1],[1,2],[2,0]]].reshape(-1,2),axis=1),axis=0,return_counts=True)
    co=vtk.vtkPolyDataConnectivityFilter();co.SetInputData(poly);co.SetExtractionModeToAllRegions();co.Update()
    assert np.all(counts==2) and co.GetNumberOfExtractedRegions()==count
    print(name,poly.GetBounds(),count,'watertight components')
for L in [60,100]:
    save(axle(L,4.30,1.45),f'lego-cross-axle-{L}mm-v3',step=True)
# Separate samples; lengths provide identification even off print bed.
samples=[(12,4.15,1.30),(16,4.30,1.45),(20,4.40,1.45),(24,4.40,1.60)]
parts=[axle(L,d,w).translate((0,8*i,0)).val() for i,(L,d,w) in enumerate(samples)]
save(cq.Compound.makeCompound(parts),'lego-axle-hub-fit-test-v3',count=4)
