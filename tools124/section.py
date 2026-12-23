import matplotlib.pyplot as plt
import trimesh as t
from shapely import Polygon,box
fig,axes=plt.subplots(2,1,figsize=(9,4.4))
for ax,v,title in zip(axes,[123,124],['V123    /    Gaps beside the insert','V124    /    Continuous support between mounts']):
 m=t.load(f'out/V{v}-chassis.stl')
 area=Polygon()
 for loop in m.section([0,0,1],[0,0,8]).discrete:
  area=area.symmetric_difference(Polygon(loop[:,:2]).buffer(0))
 area=area.intersection(box(-47.5,14,-7,21.5))
 def fill(g,color):
  for p in getattr(g,'geoms',[g]):
   ax.fill(*p.exterior.xy,color=color)
   for h in p.interiors:ax.fill(*h.xy,color='white')
 fill(area,'#203a50')
 if v==123:before=area
 else:fill(area-before,'#009c88')
 ax.set_aspect('equal');ax.axis('off');ax.set_title(title,loc='left',weight='bold',color='#203a50')
fig.text(.06,.035,'Section 8 mm above chassis bottom   •   Green shows added material   •   Both sides match')
plt.savefig('out/V124-supports.png',dpi=150,bbox_inches='tight')
