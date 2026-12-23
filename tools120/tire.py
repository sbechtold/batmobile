import cadquery as cq,math,sys
from shapely.geometry import LineString
from shapely.ops import unary_union
from pathlib import Path
O=Path('out120');O.mkdir(exist_ok=True)
glyphs={
'G':['66 68 18 08 00 60 64 34'],
'O':['00 60 68 08 00'],
'T':['08 68','38 30'],
'H':['00 08','04 64','60 68'],
'A':['00 28 48 60','13 53'],
'M':['00 08 34 68 60'],
'8':['00 60 68 08 00','04 64'],
'9':['00 60 68 08 04 64']}
def wire(r):
 return cq.Wire.makePolygon([cq.Vector(x,y,15.55) for x,y in list(r.coords)[:-1]],close=True)
def marks(front):
 radius=11.085 if front else 12.16
 size=.200 if front else .257
 def mark(ch):
  shape=unary_union([LineString([((int(p[0])-3)*size,(int(p[1])-4)*size*(.82 if front else 1)) for p in s.split()]).buffer(size*1.11,quad_segs=2,join_style='bevel') for s in glyphs[ch]])
  return cq.Solid.extrudeLinear(wire(shape.exterior),[wire(j) for j in shape.interiors],cq.Vector(0,0,.45))
 for line,sign in [('GOTHAM',1),('GT 89',-1)]:
  for i,c in enumerate(line):
   if c!=' ':
    angle=sign*(len(line)/2-.5-i)*size*12.25/radius
    yield mark(c).translate((0,sign*radius,0)).rotate((0,0,0),(0,0,1),math.degrees(angle))
 for a in [0,180]:
  for j in [-1,0,1]:
   yield cq.Workplane('XY',origin=(radius,0,15.55)).rect(1.51,.52).extrude(.45).val().rotate((radius,0,0),(radius,0,1),-24).rotate((0,0,0),(0,0,1),a+j*6.8)
def build(name):
 front=name=='front';R=13 if front else 15.125
 N=18 if front else 21
 depth=.78 if front else .98
 w=cq.Workplane('XZ').moveTo(10.035,0).lineTo(R-.85,0).lineTo(R-.24,.57).lineTo(R,.99)
 for z in (6.81,9.19):
  w=w.lineTo(R,z-.44).lineTo(R-.58,z-.24).lineTo(R-.58,z+.24).lineTo(R,z+.44)
 w=w.lineTo(R,15.01).bezier([(R,15.48),(R-.12,15.86),(R-.35,16)],includeCurrent=True).lineTo(R-.82,16).lineTo(R-.82,15.64).lineTo(10.035,15.64).close()
 # Use a continuous flat lettering bed and a narrow shoulder edge
 body=w.revolve().val()
 cuts=[]
 for j in range(N):
  for sign in [-1,1]:
   z0=8+sign*4.20
   cutter=cq.Workplane('XY',origin=(0,0,z0-3.18)).polyline([(R-depth,-.36),(R-depth,.36),(R+1.0,.72),(R+1.0,-.72)]).close().extrude(6.36).val()
   cuts.append(cutter.rotate((0,0,z0),(1,0,z0),17*sign).rotate((0,0,0),(0,0,1),(j+.25*sign)*360/N))
 body=body.cut(*cuts).clean().fuse(*marks(front)).clean()
 assert body.isValid() and len(body.Solids())==1
 body.exportStl(str(O/(name+'-skin.stl')),.003,.075,relative=False)
 print('skin',name,flush=True)
 raw=cq.importers.importStep('release/CAD/'+name+'-tire.step').val()
 step=raw.intersect(cq.Solid.makeCylinder(10.10,18,cq.Vector(0,0,-1))).fuse(body).clean()
 assert step.isValid() and len(step.Solids())==1
 cq.exporters.export(step,str(O/(name+'-tire.step')))
 print(name,'STEP volume',step.Volume(),flush=True)
if __name__=='__main__':build(sys.argv[1])
