import numpy as np
from pathlib import Path
D=Path('build/m31')
p=np.load(D/'vertices.npy')
print('Shell extent mm',np.ptp(p,axis=0))
flat=p[p[:,2]==0]
print('Bed extent mm',np.ptp(flat,axis=0))
for x,outer in [(-72.12,42),(66.88,47)]:
 for s in [-1,1]:
  mask=(abs(p[:,0]-x)<1)&(p[:,2]>20)&(p[:,2]<36)
  print('X',x,'side',s,'shoulder beyond tire',round(float((p[mask,1]*s).max()-outer),2))
for name in ['Batmobile-V30-chassis.stl','Batmobile-V30-chassis.step','front-tire.stl','rim.stl','tire.stl','chassis.stl']:
 assert (D/name.replace('V30','V31')).read_bytes()==(D.parent/'m30'/name).read_bytes()
print('Chassis and wheel comparisons passed')
# Read by eye from the supplied 489 x 1200 overhead photo, excluding background.
# Convert using bumper and fin-tip span. Sampling window is 1.5 mm wide.
old=np.load('build/m30/vertices.npy')
print('Reference row / X mm / photo width / V30 / V31')
err=[]
for row,pixels in [(1100,380),(1000,406),(920,405),(800,382),(700,355),(635,338),(540,416),(490,352),(420,453),(330,475),(260,477),(185,455),(95,391),(35,409)]:
 x=-117.3+(1188-row)*234.4/1176
 widths=[pixels*234.4/1176]+[np.ptp(a[np.abs(a[:,0]-x)<.75,1]) for a in [old,p]]
 print(row,*[round(float(k),1) for k in [x,*widths]])
 err.append(abs(np.array(widths[1:])-widths[0]))
print('Mean absolute width differences mm, V30 and V31',np.mean(err,axis=0))
