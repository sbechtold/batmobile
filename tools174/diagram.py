from build import *
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
fig=plt.figure(figsize=(12,7.2),facecolor='#f4f6f8')
navy='#132e47';teal='#00736d'
def label(x,y,s,size=12,color=navy,b=False):
 fig.text(x,y,s,fontsize=size,color=color,fontweight='bold' if b else 'normal')
label(.05,.92,'V174   /   Underside repair and insert fit',22,b=True)
label(.05,.865,'One flat patch near the front wheel well, enlarged. The opposite side received the same repair.',12)
for i,(name,title) in enumerate([('V173-shell','V173    Overlapping faces'),('V174-shell','V174    Same boundary, no overlaps')]):
 p=pts(records('out/'+name+'.stl'))
 x,y,z=p.transpose(2,0,1)
 q=p[((x>-56.06)&(x<-55.42)&(y>41.7)&(y<42.05)&(z==0)).all(1),:,:2].astype(float)
 q-=[-56,42]
 ax=fig.add_axes([.05+.48*i,.435,.42,.345])
 label(.05+.48*i,.793,title,14,teal if i else navy,True)
 ax.axis('off');ax.set_aspect('equal')
 for j in np.argsort(signed(q)):
  bad=signed(q)[j]>0
  ax.add_patch(Polygon(q[j],facecolor='#eb784e' if bad else '#d5ebe8',edgecolor='#ab3b1a' if bad else teal,lw=1.35,alpha=.74 if bad else 1))
 ax.autoscale();ax.margins(.02)
label(.05,.38,'Orange marks the three reversed triangles.',11,'#99381b')
label(.53,.38,'All 14 boundary edges stayed fixed.',11,teal)
label(.05,.286,'M2 heat-set insert seats',16,b=True)
label(.05,.227,'Six shell mounts and two battery-hatch mounts use the same stepped bore. Dimensions in millimeters.',12)
for x,a,b in [(.05,'Ø3.26 × 3.45','Pocket diameter × seat depth'),(.40,'Ø2.39','Screw-tip relief diameter'),(.71,'5.68','Total depth from entry')]:
 label(x,.124,a,20,teal,True);label(x,.075,b,11)
fig.savefig('out/V174-inspection.png',dpi=160)
