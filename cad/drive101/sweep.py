from build import *
s=runpy.run_path('cad/snap/build.py')
def aft(part):return part.rotate((0,0,0),(0,0,1),180).translate((-5.24,0,2.125))
read=s['read']
plate=read('v98/CAD/chassis-bed.step').translate((0,0,5))
cover=aft(s['install'](read('v98/CAD/compound-cover-x1.step')))
cap=read('v98/CAD/bearing-cap-x4.step').translate((0,0,-2.6)).rotate((0,0,0),(1,0,0),-90)
def check(part,env):
 assert part.intersect(env).Volume()<1e-5
 return part.distance(env)
def swept(a,b,R,S,pos,axis):
 if R==S:return cq.Solid.makeCylinder(R,b-a,pos,axis)
 return cq.Solid.makeCone(R,S,b-a,pos,axis)
def pairs(rows):
 return [(x,y,r,s) for (x,_,r,*_),(y,_,s,*_) in zip(rows,rows[1:])]
for name,part in [('deck',plate),('cover',cover)]+[('cap',cap.translate((66.88,y,15.125))) for y in [-15,15]]:
 for label,rows in [('pinion',pairs(pin)+[(6.6,6.96,3.16,3.16),(6.96,7.09,2.01,1.88)]),('journal',[(7.09,23.12,1.88,1.88)]),('ring',pairs(out)+[(5.7,10.5,4.35,4.35)])]:
  gaps=[]
  for u,v,r,t in rows:
   for dx in ([-.2,0,.2] if label=='ring' else [0,.125,.25]):
    if label=='ring':e=swept(u,v,r,t,(66.88,4.801609756705-u-dx,15.125),(0,-1,0))
    else:e=swept(u,v,r,t,(66.88-u-dx,4.801609756705,15.125),(-1,0,0))
    gaps.append(check(part,e))
  print(name,label,min(gaps),flush=True)
