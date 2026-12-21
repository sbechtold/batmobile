import cadquery as c,vtk,math
from pathlib import Path
P=Path(__file__).resolve().parent
D,W=4.66,1.75
def rect(d,w,h,z=0):return c.Workplane('XY').workplane(offset=z).rect(d,w).extrude(h)
def plus(d,w,h,z=0):return rect(d,w,h,z).union(rect(w,d,h,z))
def cylinder(r,h):return c.Workplane('XY').circle(r).extrude(h)
def bore(p,h):
 d,w=D+.20,W+.10
 return p.cut(plus(d,w,h+.4,-.2)).cut(plus(d+.4,w+.4,.4,-.1)).cut(plus(d+.4,w+.4,.4,h-.3)).clean()
def shaft(l,w):
 p=plus(D,w,l).intersect(cylinder(D/2,l)).rotate((0,0,0),(0,0,1),45).intersect(rect(4.14,4.14,l)).clean()
 p=p.faces('>Z or <Z').edges().chamfer(.23).rotate((0,0,0),(0,1,0),90)
 return p.translate((0,0,2.07))
def save(a,n,count=1):
 assert a.isValid() and len(a.Solids())==count
 for suffix in ['.stl','.step']:
  p=P/('STEP' if suffix=='.step' else 'STL')/(n+suffix);p.parent.mkdir(exist_ok=True,parents=True)
  c.exporters.export(a,str(p),tolerance=.004,angularTolerance=.05)
  if suffix=='.stl':
   r=vtk.vtkSTLReader();r.SetFileName(str(p));r.Update()
   f=vtk.vtkFeatureEdges();f.SetInputData(r.GetOutput());f.FeatureEdgesOff();f.ManifoldEdgesOff();f.BoundaryEdgesOn();f.NonManifoldEdgesOn();f.Update()
   assert f.GetOutput().GetNumberOfCells()==0
   print(n,'closed',count,'solids',tuple(round(v,4) for v in r.GetOutput().GetBounds()))
H=2.7+2.1*math.cos(math.atan(1.8))
parts={}
for k,h in [('front',12),('rear',16),('gear',H),('collar',2.7)]:
 a=c.importers.importStep(str(P/'input'/(k+'.step')))
 if k=='gear':a=a.translate((72.12,-.898390243295,-10)).rotate((0,0,0),(1,0,0),-90)
 assert abs(a.val().BoundingBox().zmax-h)<.0001
 p=bore(a.union(cylinder(2.99 if k in ('front','rear') else 2.58,h)),h)
 mask=cylinder(3.05,h+2).translate((0,0,-1))
 aa=a.cut(mask);bb=p.cut(mask)
 diff=sum(s.Volume() for q in [aa.cut(bb),bb.cut(aa)] for s in q.solids().vals())
 print(k,'outside hub symmetric difference mm3',diff);assert diff<.001
 parts[k]=p
 save(p.val(),'1-common/'+dict(front='front-rim-x2',rear='rear-rim-x2',gear='front-bicone-x1',collar='optional-collar')[k])
samples=[]
for i,w in enumerate([W-.10,W,W+.10,W+.20]):
 lab='ABCD'[i]
 samples.append(shaft(18+4*i,w).translate((0,8*i,0)).val())
 for L in [60,100,74,92]:
  folder='3-original-lengths' if L in (60,100) else '2-recessed-ends'
  save(shaft(L,w).val(),folder+'/'+lab+'-'+('front' if L<80 else 'rear')+'-'+str(L)+'mm')
 test=shaft(20,w).translate((0,0,-2.07)).rotate((0,0,0),(0,1,0),-90).rotate((0,0,0),(0,0,1),-45)
 for k,p in parts.items():
  vol=sum(s.Volume() for s in p.intersect(test).solids().vals())
  print(lab,k,'nominal overlap mm3',round(vol,5))
  assert (vol<.0001 if i<3 else vol>.01)
for i,h in enumerate([H,12,16]):samples.append(bore(cylinder(4.25,h),h).translate((39,i*11,0)).val())
save(c.Compound.makeCompound(samples),'0-test/fit-ladder',7)
