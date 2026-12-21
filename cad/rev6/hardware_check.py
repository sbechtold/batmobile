import revise as r
from revise import d,box,cyl
p=r.chassis()
motor=d.cylx(d.MFACE,d.MY,d.MZ,24,33.5)
battery=box(22,0,6.5,51,26,17)
switch=box(80,0,r.SW_TOP+.5,10.5,6,5.25)
pinion=d.cylx(d.MFACE-15.5,d.MY,d.MZ,14.5,6)
g1,g2=d.gears()
parts=[('chassis',p),('motor rear strap',r.motor_strap(-15)),('motor front clip',r.motor_strap(-39,True)),('motor front mirrored clip',r.motor_strap(-39,True).rotate((-39,d.MY,0),(-39,d.MY,1),180)),*[(f'battery strap {x}',r.battery_strap(x)) for x in r.BAT_X]]
for n,a in parts:
 for nn,b in [('motor',motor),('battery',battery),('switch',switch),('pinion',pinion),('compound gear',g1),('axle gear',g2)]:
  v=a.intersect(b).val().Volume()
  print(n,nn,round(v,5),flush=True)
