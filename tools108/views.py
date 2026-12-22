from light import *
import matplotlib.pyplot as plt
from matplotlib.path import Path as P
from matplotlib.patches import PathPatch
fig=plt.figure(figsize=(11,7),facecolor='#f5f6f7')
def title(x,y,s,size,col='#132e40',w='normal'):
 fig.text(x,y,s,fontsize=size,color=col,fontweight=w)
title(.046,.924,'V108   /   Lighter shell',23,w='bold')
title(.046,.875,'Cross sections through the shell, viewed from the front. The chassis and hardware are hidden.',12)
for i,(n,y) in enumerate([('V107',.49),('V108',.105)]):
 m=M(t.load(O/(n+'-shell.stl'))).rotate([0,-90,0])
 for j,(x,label) in enumerate([(-42,'Battery bay'),(32,'Motor bay'),(60,'Rear drive')]):
  ax=fig.add_axes([.035+.316*j,y,.302,.27]);ax.axis('off');ax.set_aspect('equal');ax.set_xlim(-51,51);ax.set_ylim(-3,53)
  ax.plot([-48,48],[0,0],lw=.9,color='#93a5b2')
  ps=[]
  for poly in m.slice(x).to_polygons():
   v=poly[:,[1,0]]*[1,-1];ps.append(P(np.vstack((v,v[:1])),closed=True))
  ax.add_patch(PathPatch(P.make_compound_path(*ps),facecolor=['#556d82','#008577'][i],edgecolor='none'))
  title(.045+.316*j,y+.265,n+'    '+label,12,['#405d75','#007369'][i],'bold')
title(.046,.056,'Same exterior and mounting locations. Sloped inner walls open into the existing underside cavity.',11)
fig.savefig(O/'V108-sections.png',dpi=175)
