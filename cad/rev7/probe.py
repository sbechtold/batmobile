import sys
from pathlib import Path
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'rev4'))
import voxel_shell as v
from scipy import ndimage as ndi
import numpy as np
s=np.load(v.W/'shell-front-drive-relief.npz')['shell']
for zz in [3.05,4.55,6.35,6.65,7.25,9.95,12.65,15.05,17.45]:
 k=np.argmin(abs(v.Z-zz));a=s[k];print('z',v.Z[k],'range')
 for xx in [-117,-110,-105,-95,-85,-75,-65,-55,-45,-39,-32,-25,-15,-5,6,15,25,38,48,58,68,78,88,98,105,110,115]:
  j=np.argmin(abs(v.X-xx)); p=v.Y[a[:,j]];p=p[p>=0]
  if len(p): print(xx,round(p.min(),1),round(p.max(),1),end='; ')
 print()
