from pathlib import Path
exec(Path(__file__).with_name('build.py').read_text().split('# Include pocket limits')[0])
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Rectangle,Circle
fig=plt.figure(figsize=(16,7),facecolor='#f3f7fa')
ink='#102d43';gray='#435e71'
def text(x,y,t,sz=15,b=False):
 fig.text(x,y,t,size=sz,color=ink if b else gray,ha='left',va='center',weight='bold' if b else 'normal')
text(.04,.92,'Rear H    /    Spring and screw orientation',26,True)
text(.04,.837,'View along the chassis with the axle across the page. The short end of the hex bar goes into the spring-side sleeve.',15)
a=fig.add_axes([.024,.29,.952,.485]);a.set_xlim(-22,22);a.set_ylim(-8,8);a.set_aspect('equal');a.axis('off')
def draw(o,c):
 for v in o.rotate((0,-90,0)).slice(.001).to_polygons():
  a.add_patch(Polygon(np.stack([v[:,1],-v[:,0]],1),ec=ink,fc=c,lw=.65))
for o,c in [(base,'#708ca7'),(caps[0]+caps[1],'#adc6dd'),(pair(move(br,.05)),'#526271'),(pair(move(end,.05)),'#008878'),(move(hub,.425),'#9156af'),(move(hc,.425),'#356dcc'),(move(shaft,.15),'#ffc050'),(move(old,.425),'#202634')]:draw(o,c)
x=np.linspace(-11.75,-5.77339,13)
a.plot(x,2.75*np.cos(np.arange(len(x))*np.pi),lw=2.8,color='#c82645')
for t,x,y,u,v in [('Straight cap',-14.6,5.8,-17.5,7.45),('Spring',-9,2.8,-10,6.3),('M2×3',-3.42,3.75,-4,6.9),('V106',1,4.1,4.1,6.7),('Offset cap',14.6,5.9,17.4,7.45),('Sleeve seat',-11.75,-2.8,-11,-6.1),('One V105 cup',-6.1,-3.7,-5.5,-7.2),('34.20 mm hex bar',8,-1.8,7.7,-5.1)]:
 a.annotate(t,(x,y),xytext=(u,v),ha='center',va='center',size=12,weight='bold',color=ink,bbox=dict(fc='#f3f7fa',ec='none',pad=1),arrowprops=dict(arrowstyle='-',color=ink,lw=1))
text(.04,.229,'1    Align the pocket 13.53 mm from the spring end with the original gear screw. Point the long hub toward the spring.',14,True)
text(.04,.153,'2    The blue cup opens toward the spring. The other end of the spring sits directly on the green sleeve.',14,True)
text(.04,.066,'Engaged position with bearings seated outward. Spring shown schematically. Wheel ends cropped. Check return by hand before power.',13)
fig.savefig(here/'Assembly-H.png',dpi=140)
