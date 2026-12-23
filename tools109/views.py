from open import *
import matplotlib.pyplot as plt
from matplotlib.path import Path as P
from matplotlib.patches import PathPatch
fig=plt.figure(figsize=(11,6.5),facecolor='#f5f6f7')
def title(x,y,s,size,col='#132e40',w='normal'):
 fig.text(x,y,s,fontsize=size,color=col,fontweight=w)
title(.046,.916,'V109   /   Wider removable floor',23,w='bold')
title(.046,.854,'Side section at the battery bay     •     Front to the left in the underside view',12)
def draw(ax,m,x,c):
 paths=[]
 for p in m.slice(x).to_polygons():
  v=p[:,[1,0]]*[1,-1];paths.append(P(np.vstack((v,v[:1])),closed=True))
 ax.add_patch(PathPatch(P.make_compound_path(*paths),facecolor=c,edgecolor='none'))
for i,(name,base) in enumerate([('V108','V107'),('V109','V109')]):
 ax=fig.add_axes([.035+i*.48,.485,.45,.286]);ax.set_aspect('equal');ax.axis('off');ax.set_xlim(10,45);ax.set_ylim(-1,12)
 for tag,color in [(name+'-shell','#354960'),(base+'-chassis','#008577'),('V107-hatch','#efac43')]:
  m=M(t.load(O/(tag+'.stl')));draw(ax,m.rotate([0,-90,0]),-40,color)
 title(.05+i*.48,.798,name+'    /    '+['Shell ledge','Chassis extension'][i],13,w='bold')
ax=fig.add_axes([.05,.027,.90,.397]);ax.set_aspect('equal');ax.axis('off');ax.set_xlim(-119,119);ax.set_ylim(-47,47)
for tag,color in [('V109-shell','#354960'),('V109-chassis','#008577'),('V107-hatch','#efac43')]:
 m=M(t.load(O/(tag+'.stl')));draw(ax,m.rotate([0,0,90]),1.2,color)
for x,tag,c in [(.07,'Shell','#354960'),(.36,'Removable chassis','#008577'),(.76,'Battery hatch','#ba6a00')]:title(x,.45,tag,12,c,'bold')
fig.savefig(O/'V109-fit.png',dpi=170)
