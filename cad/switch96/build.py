"""Run with V95 complete ZIP in cwd. Output is a retrofit only."""
import cadquery as cq, vtk, zipfile, hashlib
from pathlib import Path
D=Path('build/m96')
D.mkdir(exist_ok=True,parents=True)
with zipfile.ZipFile('Batmobile-V95-complete.zip') as z:
 p=D/'chassis.step'
 p.write_bytes(z.read('CAD/chassis.step'))
plate=cq.importers.importStep(str(p)).val()
shim=(cq.Workplane('XY').box(9,21,2.4,centered=(True,True,False)).edges('|Z').fillet(1)
      .faces('>Z').workplane().rect(6.6,11.4).cutThruAll()
      .faces('>Z').workplane().pushPoints([(0,-7.5),(0,7.5)]).hole(2.3)).val()
for ext in ['step','stl']:
 path=D/('Batmobile-V96-switch-riser.'+ext)
 cq.exporters.export(shim,str(path),tolerance=.005,angularTolerance=.05)
 print(path.name,hashlib.sha256(path.read_bytes()).hexdigest())
r=vtk.vtkSTLReader();r.SetFileName(str(path));r.Update()
e=vtk.vtkFeatureEdges();e.SetInputConnection(r.GetOutputPort());e.FeatureEdgesOff();e.ManifoldEdgesOff();e.Update()
assert e.GetOutput().GetNumberOfCells()==0
a=cq.importers.importStep(str(path.with_suffix('.step'))).val()
assert a.isValid() and len(a.Solids())==1
a=a.translate((-61,0,6.5))
slider=cq.Solid.makeBox(6,10.5,5.5,(-64,-5.25,3.4))
switch=cq.Solid.makeBox(6,20,6.5,(-64,-10,8.9))
for part in [a,switch,slider]:
 assert plate.intersect(part).Volume()<1e-6
for part in [switch,slider]:assert a.intersect(part).Volume()<1e-6
for y in [-7.5,7.5]:
 assert a.intersect(cq.Solid.makeCylinder(1,2.4,(-61,y,6.5))).Volume()<1e-6
 assert plate.intersect(cq.Solid.makeCylinder(.82,3.5,(-61,y,3))).Volume()<1e-6
print('Closed STL, valid STEP, pilot alignment and static fit pass. Tip Z3.4. Body top Z15.4.')
