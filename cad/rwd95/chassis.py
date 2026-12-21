"""V95 rear drive. Absolute road coordinates except standalone print parts."""
from pathlib import Path
import cadquery as cq,runpy
D=Path('build/m95')
s=runpy.run_path('cad/snap/build.py')
box,pin,read,save=[s[k] for k in ('box','pin','read','save')]
save.__globals__['OUT']=D
def aft(part):
 return part.rotate((0,0,0),(0,0,1),180).translate((-5.24,0,2.125))
def axial(x,y,z,r,h):return pin(x,y,z,r,h,(1,0,0))
def build():
 a=[(-87,13),(-89,16),(-99.5,19),(-99.5,27.5),(-91,27.5),(-86,20),(-55,20),(-48,25),(51,25),(56,23),(80,23),(86,28),(94.45,28),(94.45,18),(91.25,13)]
 plate=cq.Workplane('XY').workplane(offset=3).polyline(a+[(i,-j) for i,j in a[::-1]]).close().extrude(3.5).val()
 cuts=[box(-61,0,2,6.4,11.2,6)]
 posts=[]
 for side in (-1,1):
  cuts.append(pin(-61,7.5*side,2,.825,6))
  for x in (-95,91):
   cuts.extend([pin(x,23*side,2,1.15,6),pin(x,23*side,2,2.15,3.1)])
  for x in (-43.24,-11.24):
   posts.append(box(x,side*17.1,6,7,7,9))
   cuts.append(pin(x,side*17.1,10.4,.825,5))
  for x in (9.76,33.76):
   y=-3+side*17
   posts.append(box(x,y,6,7,7,16.625))
   cuts.append(pin(x,y,18.025,.825,5))
 for x,z,cy,_,L in s['stations']:
  name=('front' if x<0 else 'rear')+f'-axle-{L}-x1'
  shaft=read('print/hex-b/'+name+'.step')
  for side in (-1,1):
   y=side*cy
   posts.append(box(x,y,6,12,5.2,z-6))
   cuts.append(s['bore'](x,y,z))
   for dx in (-4.1,4.1):cuts.append(pin(x+dx,y,z-5,.825,6))
   def rod(r):return axial(L/2+y-2.8,0,2,r,5.6)
   shaft=shaft.cut(rod(3).cut(rod(1.8)))
  if x>0:shaft=shaft.cut(pin(L/2-s['LOCK'],0,2.9,1.125,1.2))
  save(shaft.clean(),name)
 # Stops for the battery and motor, leaving side access for leads.
 for x in [-54.15,-.33]:posts.append(box(x,0,6,2,21,5))
 for x in [9.76,33.76]:posts.append(box(x,-3,6,7,28,15))
 posts.extend([box(4.86,-3,6,2,16,13),box(40.79,-3,6,1.3,16,13)])
 cuts.extend([axial(5.95,-3,24.125,12.1,34.05),box(23,-3,24.125,35,24.2,10)])
 # Standard snap journals with an extended inboard thrust cheek.
 for x,side in zip(s['XS'],[1,-1]):
  post=s['tower'](x,side)
  if side==1:post=post.fuse(box(x+2.26,s['Y'],5,.58,5,6.35)).cut(s['journal'](x))
  posts.extend([aft(post),aft(box(x,-7.25,3.95,3.6,11.1,1.45))])
 plate=plate.fuse(*posts).cut(*cuts).clean()
 save(plate,'chassis')
 save(plate.intersect(box(60,0,2,30,40,28)).translate((0,0,-3)),'rear-drive-test')
if __name__=='__main__':build()
