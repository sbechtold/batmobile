import build_drive as d
g1,g2=d.gears()
a=(d.XF,d.IY,10)
# evaluate timed pair at fixed phase, opposite angular sign tested to find nominal indexing.
for phase in [0,5,10]:
 for sign in [-1,1]:
  v=[]
  for angle in [0,9,18,27]:
   p=g1.rotate(a,(a[0]+1,a[1],a[2]),angle)
   q=g2.rotate(a,(a[0],a[1]+1,a[2]),phase+sign*angle*d.NBP/d.NBG)
   try:v.append(round(p.val().intersect(q.val()).Volume(),3))
   except Exception:v.append(None)
  print('phase',phase,'sign',sign,'overlap',v,flush=True)
