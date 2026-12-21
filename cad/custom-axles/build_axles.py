from pathlib import Path
import cadquery as cq
import vtk
from vtk.util.numpy_support import vtk_to_numpy
import numpy as np

out=Path(__file__).resolve().parent
D=4.78
W=1.79
for length in (60,100):
    # Intersection of cross and circular envelope gives rounded, rotation-safe tips.
    cross=(cq.Workplane('XY').rect(D,W).extrude(length)
            .union(cq.Workplane('XY').rect(W,D).extrude(length)))
    axle=cross.intersect(cq.Workplane('XY').circle(D/2).extrude(length)).clean()
    axle=axle.faces('>Z or <Z').edges().chamfer(.20)
    assert axle.val().isValid()
    # Lay horizontally, with diagonal arms to reduce overhang when printing.
    axle=axle.rotate((0,0,0),(0,0,1),45).rotate((0,0,0),(0,1,0),90)
    bb=axle.val().BoundingBox()
    axle=axle.translate((-bb.xmin,-(bb.ymin+bb.ymax)/2,-bb.zmin))
    name=f'lego-cross-axle-{length}mm'
    cq.exporters.export(axle,str(out/(name+'.stl')),tolerance=.005,angularTolerance=.05)
    cq.exporters.export(axle,str(out/(name+'.step')))
    r=vtk.vtkSTLReader();r.SetFileName(str(out/(name+'.stl')));r.Update()
    p=r.GetOutput();f=vtk_to_numpy(p.GetPolys().GetConnectivityArray()).reshape(-1,3)
    _,cnt=np.unique(np.sort(f[:,[[0,1],[1,2],[2,0]]].reshape(-1,2),axis=1),axis=0,return_counts=True)
    co=vtk.vtkPolyDataConnectivityFilter();co.SetInputData(p);co.SetExtractionModeToAllRegions();co.Update()
    assert np.all(cnt==2) and co.GetNumberOfExtractedRegions()==1
    print(name,p.GetBounds(),len(f),'triangles, watertight')
