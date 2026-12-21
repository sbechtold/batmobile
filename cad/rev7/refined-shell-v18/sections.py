import numpy as np,matplotlib.pyplot as plt
from pathlib import Path
p=Path(__file__).resolve().parent
a=np.load(p.parent/'continuous-rear-v17/v17-mask.npz')['shell'];b=np.load(p/'export-mask.npz')['shell']
Z=-3.25+np.arange(a.shape[0])*.3;Y=-49.95+np.arange(a.shape[1])*.3;X=-120.15+np.arange(a.shape[2])*.3
fig,axs=plt.subplots(2,3,figsize=(12,6),facecolor='#22262a')
for j,xx in enumerate([-36,12,55]):
 for i,arr in enumerate([a,b]):
  ax=axs[i,j];ax.imshow(arr[:,:,np.argmin(abs(X-xx))],origin='lower',extent=[Y[0],Y[-1],Z[0],Z[-1]],aspect='equal',cmap='gray',vmin=0,vmax=1);ax.set_xlim(-49,49);ax.set_ylim(3,55);ax.set_title(('V17' if i==0 else 'V18')+' | x = '+str(xx)+' mm',color='white');ax.tick_params(colors='white',labelsize=8)
fig.suptitle('Central cavity cross-sections — white = shell material',color='white',fontsize=17);fig.tight_layout();fig.savefig(p/'cavity-sections.png',dpi=140,facecolor=fig.get_facecolor())
