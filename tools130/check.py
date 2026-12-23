from records import *
from body import solid,panel
import lzma,hashlib,struct,trimesh as t
a,b,i,j=compare()
for v in (pts(a[i]),pts(b[j])):
 x,y,z=v.transpose(2,0,1)
 y=abs(y)
 assert x.min()>91.6 and x.max()<98.7 and y.max()<33.3 and z.max()<9.7
 assert np.min(np.hypot(y,z-11.45))>9.5
 for c in [17.05,26.97]:
  assert np.min(np.hypot(y-c,z-4.96)[x>97.40])>2.45
print('Afterburner, four tips, lights, trunk, vents, wings unchanged')
for name in ['V124-chassis','V123-hatch','V113-box']:
 m=solid(t.load('out/'+name+'.stl'))
 if name=='V113-box':m=m.translate((-28.25,0,-27.9)).rotate((180,0,0)).translate((0,0,-5))
 vol=(panel()^m).volume()
 print(name,'new panel overlap',vol)
 assert abs(vol)<.00001
# Preserve original binary records for every unaffected triangle.
Path('tools130/panel.xz').write_bytes(lzma.compress(struct.pack('<I',len(i))+i.astype('<u4').tobytes()+b[j].tobytes()))
out=bytes(80)+struct.pack('<I',len(b))+np.delete(a,i,axis=0).tobytes()+b[j].tobytes()
path=Path('out/V130-shell.stl')
path.write_bytes(out)
print('Final SHA256',hashlib.sha256(out).hexdigest())
mesh=t.load(path)
assert mesh.is_volume and mesh.body_count==1 and mesh.area_faces.min()>0
print('Single watertight solid',len(mesh.faces),'triangles')
s=solid(mesh)
assert abs((s^solid(t.load('out/V124-chassis.stl'))).volume())<.0001
print('Full V124 fit passed')
