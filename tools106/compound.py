"""Regenerate only the compound STEP from the V98 archive and V102 geometry."""
import cadquery as cq,math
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

pin=[(3.35,1.50,1.89,16.55,11.8),(3.76,1.62,2.27,15.25,9.8),(5.3,1.90,3.415,16,7.55),(6.60,2.24,4.28,17,6.75)]
def make():
 old=cq.importers.importStep('old/CAD/compound-10T.step')
 body=old.cut(cq.Workplane('XY').box(20,20,10).translate((0,0,-2.35))).translate((0,0,.60))
 # Replace the journals with 3.76 diameter and buttress the heel.
 stem=cq.Workplane('XZ').polyline([(0,2.65),(3.16,2.65),(3.16,3.01),(2.01,3.01),(1.88,3.14),(1.88,19.17),(0,19.17)]).close().revolve().translate((0,0,.60))
 bevel=teeth([(x-3.35,*q) for x,*q in pin],7,90/7)
 comp=body.union(stem).union(bevel).clean()

 cq.exporters.export(comp,'release/CAD/V102-compound-7T.step')
make()
