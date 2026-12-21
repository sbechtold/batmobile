from pathlib import Path
import sys,math
import cadquery as cq
import numpy as np
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P.parent))
import build as b
sys.path.insert(0,str(P.parent))
from check import meshcheck,raster,overlap
d=b.d;m=b.m
Y=d.IY;Z=10.
# actual unchanged compound gear, journal 3.6mm diameter, 11T spur OD ~13.46mm
# drop-in envelope: round lower cradle + vertical straight-sided entry above shaft axis.
# axial tolerance .30mm each gear face, radial .35mm for teeth, .25mm journal.
shaft=(-68.62,-48.70,4.10)
spur=(-60.60,-54.40,14.20)
pin=(-68.47,-66.42,8.00)
def drop(x0,x1,diam,z=Z,top=30):
 return d.cylx(x0,Y,z,diam,x1-x0).union(b.box((x0+x1)/2,Y,z,x1-x0,diam,top-z))
def sweep():
 return drop(*shaft).union(drop(*spur)).union(drop(*pin))
def leadin():
 # widened entrance above the journal bearing centers, lower semicircular seats remain.
 # Width 4.10 at center, 5.10 at z12, with a 0.5mm-per-side entry taper.
 pts=[(Y-2.05,10),(Y+2.05,10),(Y+2.55,12),(Y+2.55,24),(Y-2.55,24),(Y-2.55,12)]
 return cq.Workplane('YZ').workplane(offset=shaft[0]).polyline(pts).close().extrude(shaft[1]-shaft[0])
def save(p,n):
 assert p.val().isValid() and len(p.solids().vals())==1,n
 cq.exporters.export(p,str(P/(n+'-assembly.stl')),tolerance=.022,angularTolerance=.08)
 cq.exporters.export(p,str(P/(n+'.step')))
 bb=p.val().BoundingBox();q=p.translate((-(bb.xmin+bb.xmax)/2,-(bb.ymin+bb.ymax)/2,-bb.zmin))
 cq.exporters.export(q,str(P/(n+'.stl')),tolerance=.022,angularTolerance=.08)
 print(n,'volume',p.val().Volume(),flush=True)
 # previous large CAD triangulation can emit duplicate internal faces: repair only if needed.
 from vtk.util.numpy_support import vtk_to_numpy,numpy_to_vtk,numpy_to_vtkIdTypeArray
 import vtk
 for f in [P/(n+'.stl'),P/(n+'-assembly.stl')]:
  rr=vtk.vtkSTLReader();rr.SetFileName(str(f));rr.Update();poly=rr.GetOutput()
  ff=vtk_to_numpy(poly.GetPolys().GetConnectivityArray()).reshape(-1,3)
  edges=np.sort(ff[:,[[0,1],[1,2],[2,0]]].reshape(-1,2),axis=1);_,cnt=np.unique(edges,axis=0,return_counts=True)
  if np.any(cnt!=2):
   xyz=vtk_to_numpy(poly.GetPoints().GetData());pts,idx,inv=np.unique(np.round(xyz,5),axis=0,return_index=True,return_inverse=True);tri=inv[ff]
   tri=tri[(tri[:,0]!=tri[:,1])&(tri[:,0]!=tri[:,2])&(tri[:,1]!=tri[:,2])]
   _,iv,counts=np.unique(np.sort(tri,axis=1),axis=0,return_inverse=True,return_counts=True);tri=tri[counts[iv]==1]
   po=vtk.vtkPoints();po.SetData(numpy_to_vtk(pts,deep=True));cells=vtk.vtkCellArray()
   cells.SetData(numpy_to_vtkIdTypeArray(np.arange(0,3*(len(tri)+1),3,dtype=np.int64),deep=True),numpy_to_vtkIdTypeArray(tri.astype(np.int64).ravel(),deep=True))
   pp=vtk.vtkPolyData();pp.SetPoints(po);pp.SetPolys(cells)
   norm=vtk.vtkPolyDataNormals();norm.SetInputData(pp);norm.ConsistencyOn();norm.AutoOrientNormalsOn();norm.SplittingOff();norm.Update()
   wr=vtk.vtkSTLWriter();wr.SetFileName(str(f));wr.SetInputConnection(norm.GetOutputPort());wr.SetFileTypeToBinary();wr.Write()
  meshcheck(f)
  rr=vtk.vtkSTLReader();rr.SetFileName(str(f));rr.Update();poly=rr.GetOutput();ff=vtk_to_numpy(poly.GetPolys().GetConnectivityArray()).reshape(-1,3);e=np.sort(ff[:,[[0,1],[1,2],[2,0]]].reshape(-1,2),axis=1);_,ct=np.unique(e,axis=0,return_counts=True);assert np.all(ct==2),f
if __name__=='__main__':
 old=cq.importers.importStep(str(b.F/'batmobile-front-drive-chassis-v6.step'))
 env=sweep()
 print('prior chassis / straight-down clearance envelope overlap mm3',old.intersect(env).val().Volume(),flush=True)
 for n,a in [('shaft',drop(*shaft)),('spur',drop(*spur)),('pinion',drop(*pin))]:
  hit=old.intersect(a);print('prior',n,'obstruction mm3',hit.val().Volume(),flush=True)
  if hit.val().Volume()>.01:
   bb=hit.val().BoundingBox();print('bounds',[bb.xmin,bb.xmax,bb.ymin,bb.ymax,bb.zmin,bb.zmax],flush=True)
 new=old.cut(env).cut(leadin()).clean()
 print('new chassis / drop envelope overlap mm3',new.intersect(env).val().Volume(),flush=True)
 assert new.intersect(env).val().Volume()<1e-5
 save(new,'batmobile-front-drive-chassis-v7-drop-in')
 # lightweight test section includes gear journals, original axle bearing and motor saddle supports.
 t=new.intersect(b.box(-54,0,2.8,88,58,40)).clean()
 save(t,'front-drive-test-chassis-v7-drop-in')
 g=cq.importers.importStep(str(P.parent.parent/'rev5/out/front-drive-compound-gear-test.step'))
 cover=cq.importers.importStep(str(P.parent/'cover-v7/front-drive-one-piece-cover-v7-flat.step'))
 # verify four existing screw bore walls by annular check in a 2mm zone near top
 for x in b.KX:
  for y in b.KY:
   ring=b.cyl(x,y,10.2,3.4,1.7).cut(b.cyl(x,y,10.1,1.65,1.9))
   cov=new.intersect(ring).val().Volume()/ring.val().Volume()
   print('screw boss',x,y,'annular wall fraction',round(cov,4),flush=True)
   assert cov>.99
 for z in [0,1,2,3,4,6,10,15]:
  print('gear at lift',z,'intersection mm3',round(new.intersect(g.translate((0,0,z))).val().Volume(),6),flush=True)
 print('cover/chassis',new.intersect(cover).val().Volume(),flush=True)
 # Chassis is purely subtractive; current shell and additional hardware clearances cannot worsen.
 print('material removed mm3',old.val().Volume()-new.val().Volume(),flush=True)
