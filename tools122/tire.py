import cadquery as cq,math,sys
from pathlib import Path
O=Path('out122');O.mkdir(exist_ok=True)
def build(name):
 front=name=='front';R=13 if front else 15.125
 N=18 if front else 21
 depth=.78 if front else .98
 w=cq.Workplane('XZ').moveTo(10.035,0).lineTo(R-.85,0).lineTo(R-.24,.57).lineTo(R,.99)
 for z in (6.81,9.19):
  w=w.lineTo(R,z-.44).lineTo(R-.58,z-.24).lineTo(R-.58,z+.24).lineTo(R,z+.44)
 # Shoulder and bead form a continuous convex sidewall between the raised rim lip and tread
 center=11.25 if front else 12.00
 w=(w.lineTo(R,14.92)
    .bezier([(R,16.01),(center+.89,16.72),(center,16.72)],includeCurrent=True)
    .bezier([(center-(.64 if front else .96),16.72),(10.43,16),(10.13,16)],includeCurrent=True)
    .lineTo(10.035,16).close())
 body=w.revolve().val()
 cuts=[]
 for j in range(N):
  for sign in [-1,1]:
   z0=8+sign*4.20
   cutter=cq.Workplane('XY',origin=(0,0,z0-3.18)).polyline([(R-depth,-.36),(R-depth,.36),(R+1.0,.72),(R+1.0,-.72)]).close().extrude(6.36).val()
   cuts.append(cutter.rotate((0,0,z0),(1,0,z0),17*sign).rotate((0,0,0),(0,0,1),(j+.25*sign)*360/N))
 body=body.cut(*cuts).clean()
 assert body.isValid() and len(body.Solids())==1
 body.exportStl(str(O/(name+'-skin.stl')),.005,.105,relative=False)
 print('skin',name,flush=True)
 raw=cq.importers.importStep('release/CAD/'+name+'-tire.step').val()
 step=raw.intersect(cq.Solid.makeCylinder(10.065,18,cq.Vector(0,0,-1))).fuse(body).clean()
 assert step.isValid() and len(step.Solids())==1
 cq.exporters.export(step,str(O/(name+'-tire.step')))
 print(name,'STEP volume',step.Volume(),flush=True)
if __name__=='__main__':build(sys.argv[1])
