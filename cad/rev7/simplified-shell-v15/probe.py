from pathlib import Path
import sys,numpy as np
from scipy import ndimage as ndi
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent))
from check import raster,v
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
s=raster(P.parent/'out/batmobile-drive-clearance-body-v6-assembly.stl')
a=np.load(v.W/'outer.npz');outer=a['outer'];core=a['core'];X,Y,Z=v.X,v.Y,v.Z
print('counts',s.sum(),outer.sum(),core.sum(),flush=True)
np.savez_compressed(P/'base.npz',shell=s)
fig,axs=plt.subplots(3,4,figsize=(17,10))
for ax,xx in zip(axs.ravel(),[-110,-95,-80,-72,-60,-39,-15,20,50,66,91,105]):
 k=np.argmin(abs(X-xx));img=np.zeros((len(Z),len(Y),3));img[:]=1
 img[core[:,:,k]]=[.72,.85,.96];img[s[:,:,k]]=[.12,.20,.30]
 ax.imshow(img,origin='lower',extent=[Y[0],Y[-1],Z[0],Z[-1]],aspect='equal');ax.set_xlim(-42,42);ax.set_ylim(4,48);ax.set_title('x='+str(xx))
fig.tight_layout();fig.savefig(P/'cross.png',dpi=100)
fig,axs=plt.subplots(2,3,figsize=(18,8))
for ax,zz in zip(axs.ravel(),[6.65,9,12,15,18,24]):
 k=np.argmin(abs(Z-zz));img=np.ones((len(Y),len(X),3));img[core[k]]=[.72,.85,.96];img[s[k]]=[.12,.20,.30];ax.imshow(img,origin='lower',extent=[X[0],X[-1],Y[0],Y[-1]],aspect='equal');ax.set_xlim(-119,117);ax.set_ylim(-45,45);ax.set_title('z='+str(zz))
fig.tight_layout();fig.savefig(P/'plan.png',dpi=100)
