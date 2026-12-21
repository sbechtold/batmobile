from voxel_shell import *
from pathlib import Path
a=np.load(W/'shell.npz');s=a['shell'].copy();o=a['outer'];original=s.copy()
def boxcut(x0,x1,y0,y1,z0,z1):
 s[np.ix_((Z>=z0)&(Z<=z1),(Y>=y0)&(Y<=y1),(X>=x0)&(X<=x1))]=False
# Swept clearances in the opening for vertical removal of shell.
for x,y,z in [(XF,11,ZF),(XR,15,ZR)]:
 for yy in [-y,y]:
  boxcut(x-9.6,x+9.6,yy-5.6,yy+5.6,6.2,z+6.2)
# Front axle rotating envelope across the body, rear same. Remove all downward sweep
# where the shell is lifted off, but do not cut out the external fender arch.
for x,z,track,width in [(XF,ZF,TF,WF),(XR,ZR,TR,WR)]:
 boxcut(x-3.2,x+3.2,-(track/2-width/2),track/2-width/2,6.2,z+3.2)
# tray with removable motor and provisional battery envelope.
boxcut(9.4,50.6,-16.6,16.6,6.2,12.7)
boxcut(13.4,46.6,-11.6,11.6,8,29.6)
boxcut(-49,-1,-17.6,17.6,6.2,22.2)
# slot for 22mm rear gear center +/-7mm and its vertical sweep
boxcut(XR-11.6,XR+11.6,-7.6,7.6,6.2,ZR+11.6)
# Remove any closed cavities and isolated voxel fragments. Do not alter intended open cavity.
s=ndi.binary_fill_holes(s)
s,_,c=largest(s)
print('clearance volume',round((original&~s).sum()*H**3,2),'components',sorted(c[c>0],reverse=True)[:10])
np.savez_compressed(W/'shell-cleared.npz',shell=s)
