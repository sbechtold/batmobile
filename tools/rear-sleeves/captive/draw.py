from pathlib import Path
exec((Path(__file__).parent/'build.py').read_text().split('for n,k,r in')[0])
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Rectangle,Circle
fig=plt.figure(figsize=(16,9),facecolor='#f4f7fa')
ink='#112b43';gray='#42586c';teal='#008979';blue='#375b91';sky='#7aade0';steel='#697683';copper='#cf581a'
def lab(x,y,t,s=13,c=ink,b=False):
 fig.text(x,y,t,ha='left',va='center',size=s,color=c,weight='bold' if b else 'regular')
def leader(a,t,x,y,u,v):
 a.annotate(t,(x,y),xytext=(u,v),size=12,weight='bold',color=ink,ha='center',va='center',arrowprops=dict(arrowstyle='-',color=ink,lw=1),bbox=dict(fc='#f4f7fa',ec='none',pad=1))
def panel(pos,x,y):
 a=fig.add_axes(pos);a.set_xlim(*x);a.set_ylim(*y);a.set_aspect('equal');a.axis('off');return a
def section(a,m,col):
 for r in m.rotate((0,-90,0)).slice(.001).to_polygons():
  a.add_patch(Polygon(np.stack([r[:,1],-r[:,0]],1),ec=ink,lw=.65,fc=col))
lab(.04,.938,'Rear drive E    /    Bearing installation',26,ink,True)
lab(.04,.879,'Cross-section through the rear axle    •    Four printed parts    •    Two MR106ZZ bearings    •    No spring',15,gray)
a=panel([.028,.375,.944,.46],(-45,45),(-11.9,11.9))
for o,c in [(base,blue),(caps[0]+caps[1],sky),(pair(br),steel),(rotor,teal)]:section(a,o,c)
for args in [('Straight cap',-14,5.7,-20,9.8),('Offset cap',14.5,5.7,20,9.8),('14T bicone',-.1,4,0,10),('Wheel hex',38,1.7,37,6),('Ø5.90 journal',-23,2.5,-32,6),('Flat stop',12.4,-3.2,7,-7.5),('Bearing',14.6,-4.2,23,-7.5),('Chassis',-7,-8,-19,-9.3)]:leader(a,*args)
for i,side in enumerate([-1,1]):
 x=.035+i*.317
 lab(x,.326,['Straight cap','Offset cap'][i],17,blue,True)
 lab(x,.278,['Long gear hub faces this side.','Short ear goes by the compound gear.'][i],12,gray)
 a=panel([x,.028,.27,.217],(-11,11),(-5,5))
 for poly in caps[i].project().to_polygons():
  v=poly.copy();v[:,1]=(poly[:,1]-side*13.5)*side
  if np.ptp(v[:,0])>5:a.add_patch(Polygon(v,fc=sky,ec=ink))
 for bolt in bolts[2*i:2*i+2]:
  X,Y,_,U,V,_=bolt.bounding_box();pos=((X+U)/2,(Y+V)/2*side-13.5)
  for radius,color in [(2.0,'#e4edf7'),(1.16,ink)]:a.add_patch(Circle(pos,radius,fc=color,ec=ink))
lab(.67,.326,'Captive pocket',17,blue,True)
lab(.67,.278,'Both lips retain the outer ring.',12,gray)
a=panel([.675,.016,.26,.226],(10,18.2),(1,7.9))
for o,c in [(caps[1],sky),(br,steel),(rotor,teal)]:section(a,o,c)
leader(a,'Lip',16.5,4.8,17.3,7.1)
leader(a,'Stop',12.55,3.24,11.3,5.4)
fig.savefig(P/'Assembly-E.png',dpi=155)
