import sys
sys.path.insert(0,'tools107')
from build import *
def loft(rows):
 meshes=[]
 for (x,a),(u,b) in zip(rows,rows[1:]):
  for j in range(len(a)-1):
   p=[(i,y,h) for i,r in [(x,a),(u,b)] for y,z in r[j:j+2] for h in [3.5,z]]
   meshes.append(md.Manifold.hull_points(p))
 return md.Manifold.batch_boolean(meshes,md.OpType.Add)
def shell(s):
 # Straight cheeks on the two middle insert columns. Stop inside existing roof.
 col=md.Manifold.hull_points([(x,y,z) for x in [17,25] for y in [17.5,27] for z in [17.98,52-y]])
 # Refill old pockets within body only. Leave axle port open through both sides.
 outer=[(45.86,33.35,37,28.9,16),(51,27.2,35.5,27.1,16),(57,26.5,33.2,24,16),(66,26.5,29,20.1,16),(75,26.5,25.4,20,16),(77.1,26.5,24.8,19.9,15),(81.1,26.5,23.4,16.8,13),(83.25,22,20.5,16,13)]
 fill=loft([(x,[(0,h),(9,h),(19.5,k),(w,z)]) for x,w,h,k,z in outer])
 slot=box(63.23,70.22,19.45,30,2,11.7)+md.Manifold.cylinder(12,3.495,quality=100).rotate((-90,0,0)).translate((66.725,19,11.7))
 # Broad shoulders clear the caps and screw heads. One tapered rear return.
 rows=[(45.86,25.25,11.03,36.04),(50,25.25,10.2,34.4),(51.75,23.25,9.875,33.75),(57,23.26,8.98,31.95),(63,19.47,6,32.11),(70,19.47,6,29.29),(73,19.47,6,28.79),(77,19.47,6,24.59),(82,19.47,6,19.19)]
 void=loft([(x,[(0,h),(r,h),(w,h-1.04*(w-r))]) for x,w,r,h in rows])
 # keep rear slope near wheel wells within existing lightening envelope
 return ((s+pair(col)+pair(fill-slot))-pair(void)).simplify(0.000006)
if __name__=='__main__':
 s=M(t.load(O/'V109-shell.stl'));b=shell(s)
 print('cc before after',s.volume()/1000,b.volume()/1000)
 save(b,'V115-shell')
