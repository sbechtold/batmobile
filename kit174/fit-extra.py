from pathlib import Path
import trimesh as t,manifold3d as md,numpy as np,zipfile
def solid(p):
 m=t.load(p)
 assert m.is_volume and m.is_watertight
 return md.Manifold(md.Mesh64(m.vertices,m.faces.astype('uint64')))
kit=Path('release174/Batmobile-V174-Complete')
c=solid(kit/'01 Body/1x Chassis.stl').translate([0,0,5])
b=solid(kit/'02 Power/1x Battery box.stl').rotate([180,0,0]).translate([-28.25,0,27.9])
v=abs((c^b).volume())
print('Battery box / plate using exact STL transform',v)
assert v<.0001
for p in kit.rglob('*.stl'):
 if p.name=='1x Body shell.stl':continue
 m=t.load(p)
 assert m.is_volume and m.is_watertight and m.body_count==(4 if 'Full set' in str(p) else 1),p
 print('Closed STL',p.name,m.body_count)
for p in kit.rglob('*.3mf'):
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None and '3D/3dmodel.model' in z.namelist()
  assert not any(f.endswith('.gcode') for f in z.namelist())
 print('Unsliced 3MF',p.name)
