from check import *
# Use swept component envelope, generously 0.6mm clearance, from underside to allow easy removal.
# Keep relief local to central drivetrain and battery supports.
s=shell.copy()
z=Z[:,None,None];x=X[None,None,:];y=Y[None,:,None]
# Gear rotating envelope + motor/battery and keeper hardware. Raster exact chassis and swept
# cylinders over known gear positions; then downward sweep, clipped at the original seam.
gear=cylinder_x(-68.5,-64.7,d.IY,10,3.75)|cylinder_x(-60.5,-54.5,d.IY,10,6.85)|cylinder_x(-64.7,-49,d.IY,10,1.85)
# Include pinion and wheel gear rotational envelopes, straps, and switch.
axle=( (x-d.XF)**2+(z-10)**2<=6.2**2 ) & (y>=-3.0)&(y<=1.6)
battery=(x>=-5)&(x<=49)&(abs(y)<=13.5)&(z>=6.5)&(z<=24.5)
keeper=np.zeros(SHAPE,bool)
for xx in [-63.3,-52.2]:keeper|=(abs(x-xx)<=1.5)&(abs(y-d.IY)<=4.6)&(z>=12)&(z<=14.3)
# don't re-cut original screw bosses or existing bearing blocks: only new supports in central region.
newch=ch&(x>=-69)&(x<=51)&(abs(y)<=18.7)&(z>=6.5)
raw=gear|axle|battery|keeper|newch|motor|pin|flange
raw=ndi.binary_dilation(raw,structure=ball(2))
sweep=np.maximum.accumulate(raw[::-1],axis=0)[::-1]
clear=sweep&(z>=6.5)&(x>=-81)&(x<=53)&(abs(y)<=19.4)
dropped=s&clear
s&=~clear
s,_,c=largest(s)
print('relief material removed mm3:',round(dropped.sum()*H**3,2))
print('solid shell components:',len(c[c>0])-1)
check('new shell-chassis',s,ch);check('new shell-gear1',s,g1);check('new shell-gear2',s,g2)
# Save new mask without modifying approved shell sources
np.savez_compressed(W/'shell-front-drive-relief.npz',shell=s)
