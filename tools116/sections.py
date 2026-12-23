from shell import *
import matplotlib.pyplot as plt
fig,axes=plt.subplots(3,1,figsize=(11,8.6))
m=[M(t.load(O/('V%d-shell.stl'%n))) for n in (115,116)]
for ax,(name,l,r,y,z) in zip(axes,[('Front wheel well to battery box',-67,-46,18.5,None),('Cockpit above the motor strap',-13,16.96,8,None),('Rear shoulder to axle opening',34,63,0,12)]):
 for o,col,lab in zip(m,['#b56736','#007575'],['V115','V116']):
  def height(x):
   if z:return o.ray_cast((x,0,z),(x,50,z))[0].distance*50
   return o.ray_cast((x,y,0),(x,y,50))[0].distance*50
  xs=np.linspace(l+.001,r-.001,1000)
  ys=np.array([height(x) for x in xs])
  print(name,lab,'max change',round(np.abs(np.diff(ys)).max(),4),'mm per',round(xs[1]-xs[0],4),'mm')
  ax.plot(xs,ys,color=col,label=lab,linewidth=2.6,linestyle='--' if lab=='V115' else '-')
 ax.set_title(name,loc='left',fontweight='bold',fontsize=14)
 ax.set_title(('Plan at Z = 12 mm' if z else f'Section at Y = {y} mm'),loc='right',fontsize=11)
 ax.spines[['top','right']].set_visible(False);ax.grid(alpha=.18);ax.set_ylabel('Half-width (mm)' if z else 'Height (mm)');ax.set_xlim(l,r)
axes[0].legend(loc='lower right',frameon=False,ncol=2)
axes[-1].set_xlabel('Chassis X (mm)   /   Front to rear')
fig.tight_layout(pad=2);fig.savefig('out/V116-sections.png',dpi=160)
