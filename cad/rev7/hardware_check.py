from check import *
ch=cq.importers.importStep(str(F/'batmobile-front-drive-chassis-v6.step'))
cv=cq.importers.importStep(str(F/'front-drive-one-piece-cover-v6.step'))
g1,_=d.gears();g2=driven()
motor=d.cylx(d.MFACE,d.MY,d.MZ,24,33.5); battery=box(22,0,6.5,51,26,17); pin=d.cylx(d.MFACE-15.5,3,19,14.5,6)
switch=box(80,0,7,10.5,6,5.25)
for n,p in [('motor',motor),('battery',battery),('pinion',pin),('switch',switch),('compound',g1),('bevel',g2)]:
 for nn,a in [('chassis',ch),('cover',cv)]:
  print(nn,n,round(a.intersect(p).val().Volume(),5),flush=True)
for x in r.MOTOR_X:
 a=r.motor_strap(x,clip=(x==-39))
 print('strap',x,ch.intersect(a).val().Volume(),flush=True)
 if x==-39:print('mirror',ch.intersect(a.rotate((x,d.MY,0),(x,d.MY,1),180)).val().Volume(),flush=True)
for x in r.BAT_X:print('bat strap',x,ch.intersect(r.battery_strap(x)).val().Volume(),flush=True)
for size,xx,zz,yy in [('front',m.XF,m.ZF,26),('rear',m.XR,m.ZR,31)]:
 tire=cq.importers.importStep(str(P.parent/'custom-wheels/out'/f'batmobile-{size}-tpu-tire.step'))
 for side in [-1,1]:
  p=tire.rotate((0,0,0),(1,0,0),-90*side).translate((xx,yy*side,zz))
  print('tire',size,side,'chassis overlap',round(p.intersect(ch).val().Volume(),5),flush=True)
