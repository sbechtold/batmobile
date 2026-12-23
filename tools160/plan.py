from records import *
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
def lines(part):
 p=pts(records('out/'+part+'.stl'))
 p=p[(p[:,:,0].min(1)<-70)&(p[:,:,2].min(1)<1.05)&(p[:,:,2].max(1)>1.05)]
 a=p.reshape(-1,3);b=np.roll(p,1,axis=1).reshape(-1,3)
 i=(a[:,2]-1.05)*(b[:,2]-1.05)<0
 a=a[i];b=b[i]
 return (a+(b-a)*((1.05-a[:,2:])/(b[:,2:]-a[:,2:]))).reshape(-1,2,3)[:,:,[1,0]]
fig,axes=plt.subplots(1,2,figsize=(13,5.6),facecolor='#f5f7fa')
for ax,(shell,plate,x,y) in zip(axes,[(159,124,-95,23),(160,160,-82.5,7.25)]):
 for part,color in [(f'V{shell}-shell','#1c334b'),(f'V{plate}-chassis','#00877a')]:
  ax.add_collection(LineCollection(lines(part),color=color,lw=1.7,capstyle='round'))
 ax.scatter([-y,y],[x,x],color='#d75024',s=30)
 ax.axhline(-72.12,color='#64748b',ls='--',lw=1)
 ax.set(xlim=(-35,35),ylim=(-69,-116),aspect='equal')
 ax.axis('off')
 ax.set_title(f'V{shell} shell   /   V{plate} chassis',fontsize=15,weight='bold',color='#1c334b')
 ax.text(0,-68.9,f'X {x:g} mm     Y ±{y:g} mm',ha='center',va='top',color='#ba471b',fontsize=12)
fig.text(.5,.94,'Front section  •  1.05 mm above the bed',ha='center',fontsize=17,weight='bold')
fig.text(.5,.026,'Navy   shell         Teal   chassis         Orange   screw axes         Dashed   front axle',ha='center',fontsize=12)
fig.subplots_adjust(wspace=.07,left=.025,right=.975,top=.845,bottom=.08)
fig.savefig('out/V160-mounts.png',dpi=160)
