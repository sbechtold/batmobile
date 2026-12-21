"""Sample actual assembly STL and plot it against hand-picked image coordinates."""
from pathlib import Path
import numpy as np
D=Path('build/m36')
# User's side photo, road y=1035 and bumper to fin x=201..1766
side=[(201,952),(250,913),(320,863),(370,836),(410,819),(429,807),(550,805),(750,806),(855,808),(910,752),(968,739),(1125,708),(1158,700),(1175,676),(1204,674),(1250,683),(1335,719),(1410,701),(1510,675),(1610,660),(1700,657),(1737,660),(1766,683)]
# User's 489 x 1200 plan. Half-width averaged over left and right.
top=[(1188,76),(1176,135),(1150,168),(1100,190),(1000,203),(920,202),(800,191),(700,177),(635,169),(585,182),(540,208),(515,190),(490,176),(450,211),(420,226),(330,237),(260,238),(185,227),(140,212),(115,194),(95,195),(35,204),(12,202)]
ref=[np.array([[-117.45+(x-201)*234.4/1565,(1035-z)*234.4/1565] for x,z in side]),np.array([[-117.45+(1188-x)*234.4/1176,y*234.4/1176] for x,y in top])]
# Register the front profile separately, as perspective changes the photo wheelbase.
axle_ref=np.array([[-72.12+(x-457)*139/980,(1035-z)*139/980] for x,z in side])
t=np.memmap(D/'shell.stl',dtype=[('n','f4',3),('v','f4',(3,3)),('tag','u2')],mode='r',offset=84)['v']
xs=np.arange(-117.25,117,.5)
a=np.zeros((2,len(xs)))
for start in range(0,len(t),50000):
 v=t[start:start+50000].reshape(-1,3)
 index=np.clip(np.floor((v[:,0]+117.5)*2).astype(int),0,len(xs)-1)
 for i in (0,1):np.maximum.at(a[i],index,v[:,2-i])
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="985" viewBox="0 0 1600 985"><rect width="1600" height="985" fill="#111b27"/>']
def title(x,y,s,c='white',size=26):
 svg.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="DejaVu Sans" font-size="{size}">{s}</text>')
title(58,51,'36    /    Silhouette check',size=33)
title(860,51,'Shell STL','#63ddd8')
title(1080,51,'Photo landmarks','#ffb067')
title(1280,51,"Axle aligned","#dc9cff")
for i,(label,base) in enumerate([('Side   /   highest point',504),('Top   /   half width from centerline',912)]):
 title(58,111+442*i,label)
 for y in range(0,61-10*i,10):
  svg.append(f'<path d="M85 {base-y*6} h1460" stroke="#324251"/>')
  title(40,base-y*6+6,str(y),'#bac8d3',17)
 for x0 in [-72.12,66.88]:
  svg.append(f'<path d="M{810+x0*6} {base} v-{360-60*i}" stroke="#90a0b0" stroke-dasharray="8 5"/>')
 for pts,col in [(np.c_[xs,a[i]],'#63ddd8'),(ref[i],'#ffb067')]+([(axle_ref,'#dc9cff')] if i==0 else []):
  coords=' '.join(f'{810+6*x:.2f},{base-6*y:.2f}' for x,y in pts)
  svg.append(f'<polyline fill="none" stroke="{col}" stroke-width="3" points="{coords}"/>')
  if col=='#ffb067':
   for x,y in pts:svg.append(f'<circle cx="{810+6*x}" cy="{base-6*y}" r="4" fill="{col}"/>')
 print(label,'mm     x / manual photo / shell')
 for x,y in ref[i]:print('%6.1f %6.1f %6.1f'%(x,y,np.interp(x,xs,a[i])))
title(58,960,'Millimeters    /    Dashed lines mark the model axles. Photos scaled by overall length, without lens correction.','#bac8d3',21)
(D/'outlines.svg').write_text(''.join(svg)+'</svg>')
