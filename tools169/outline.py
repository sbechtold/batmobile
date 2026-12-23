from records import *
# Approximate proportions from the front tracing. Perspective affects
# depth, so compare fractions only at the shoulder and opening.
print('reference width fractions, surround and inner line',213/525,140/525)
for ver in (168,169):
 p=pts(records(f'out/V{ver}-shell.stl')).reshape(-1,3)
 p=p[p[:,0]<-85]
 x,y,z=p.T
 width=np.ptp(y)
 center=np.abs(z-17.9)<.2
 rim=center&(abs(y)<18)&(x<-95.9)&(x>-98.7)
 seat=center&(x<-91.9)&(x>-92.2)&(abs(y)>11.25)
 lip=(abs(y)<.07)&(z<6)
 arch=(abs(y)<.07)&(z>31)
 lamps=(abs(y)>18)&(z<9.25)&(z>4.75)
 print(ver,'nose width, shoulder span and throat diameter mm',width,np.ptp(y[rim]),2*min(abs(y[seat])))
 print('normalized',np.ptp(y[rim])/width,2*min(abs(y[seat]))/width)
 print('lower reach, upper reach, forward lamp surround mm',-x[lip].min(),-x[arch].min(),-x[lamps].min())
