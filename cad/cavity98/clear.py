from collisions import *
shell=load(D/'Batmobile-V98-shell.stl').translate((0,0,5))
for x,tag in [(9.76,'strap-motor1'),(33.76,'strap-aft')]:
 part=load('v97/Mechanics/motor-screw-down-strap.stl').rotate((0,-90,0)).translate((x+4,-3,30.775))
 for k,b in objs.items():
  if k!=tag:
   assert check(part,b)<1e-4,(k,check(part,b))
 print('Print strap at X',x,'closest shell distance',shell.min_gap(part,5),flush=True)
 assert shell.min_gap(part,5)>.59
for k,b in objs.items():
 if k=='plate' or k.startswith('M2-body'):continue
 g=shell.min_gap(b,5)
 print('Closest distance (capped at 5)',k,g)
 assert g>.001,(k,g)
print('Plate intersection volume',check(shell,objs['plate']))
assert check(shell,objs['plate'])<.0001
for x,z,L in [(-72.12,13,76),(66.88,15.125,86)]:
 shaft=m.Manifold.cylinder(L+.4,4/3**.5,quality=120).rotate((-90,0,0)).translate((x,-L/2-.2,z))
 print('Full shaft envelope to shell',x,shell.min_gap(shaft,5))
 assert shell.min_gap(shaft,5)>.2
