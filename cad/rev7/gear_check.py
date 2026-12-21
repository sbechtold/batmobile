from build import *
g1,_=d.gears()
# Evaluate paired rotation at several angles. For each axial setting use rigid phase 0,
# previous test indicated sign -1. Collision small is expected under imperfect mesh approximations.
axis=(m.XF,d.IY,10)
for offset in [0,-.25,-.5,-.75]:
 g2=driven().translate((0,offset,0))
 vals=[]
 for angle in [0,9,18,27]:
  p=g1.rotate(axis,(axis[0]+1,axis[1],axis[2]),angle)
  q=g2.rotate(axis,(axis[0],axis[1]+1,axis[2]),-angle*d.NBP/d.NBG)
  vals.append(round(p.val().intersect(q.val()).Volume(),4))
 print('axial offset',offset,'overlap mm3',vals,flush=True)
