"""V101 experimental matched 7:14 replacement. Millimeters, small bevel at Z0."""
from pathlib import Path
import runpy,math
g=runpy.run_path('cad/wide10/build.py')
cq,save,teeth=g['cq'],g['save'],g['teeth']
D=Path('build/m101')
D.mkdir(exist_ok=True,parents=True)
save.__globals__['D']=D
pin=[(3.35,1.54,1.99,13,9),(3.76,1.64,2.28,13.8,9.05),(5.3,1.90,3.415,16,7.55),(6.60,2.24,4.28,17,6.75)]
out=[(2.13,3.00,4.04,5.65,3.85),(2.49,3.02,4.85,6.2,3.65),(2.96,3.29,6.20,7.25,3.5),(4.25,3.45,5.94,7,3.6),(5.7,3.18,4.1,6,5.2)]
def make():
 old=cq.importers.importStep('v98/CAD/compound-10T.step')
 body=old.cut(cq.Workplane('XY').box(20,20,10).translate((0,0,-2.35))).translate((0,0,.60))
 # Replace the journals with 3.76 diameter and buttress the heel.
 stem=cq.Workplane('XZ').polyline([(0,2.65),(3.16,2.65),(3.16,3.01),(2.01,3.01),(1.88,3.14),(1.88,19.17),(0,19.17)]).close().revolve().translate((0,0,.60))
 bevel=teeth([(x-3.35,*q) for x,*q in pin],7,90/7)
 comp=body.union(stem).union(bevel).clean()
 save(comp,'V101-compound-7T',comp)
 ring=teeth([(10.5-y,*q) for y,*q in out[::-1]],14,0)
 hub=cq.Workplane('XZ').polyline([(0,0),(4.35,0),(4.35,3.35),(3.1,4.8),(0,4.8)]).close().revolve()
 ring=ring.union(hub).cut(g['socket'](0,8.45,False)).cut(cq.Solid.makeCylinder(.825,3,(0,1.8,1.85),(0,1,0))).clean()
 save(ring,'V101-axle-14T',ring)
 for label,rows in [('V98',[(3.95,1.66,2.4,7.8,6.75),(4.65,1.81,2.99,7.7,5.8),(5.4,2.12,4.05,8.6,4.5)]),('V101',pin),('output',out)]:
  print(label,'root, crest chords',[(round(2*r*math.sin(math.radians(a)),3),round(2*t*math.sin(math.radians(b)),3)) for x,r,t,a,b in rows])
if __name__=='__main__':make()
