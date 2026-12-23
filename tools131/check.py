from records import *
from body import solid,md
import lzma,hashlib,struct,trimesh as t
a,b,i,j=compare()
# Mirror the entire new right-side patch, including its triangulation.
patch=b[j].copy()
half=patch[pts(patch)[:,0,1]>0]
other=half.copy()
v=pts(half)[:,[0,2,1],:].copy()
v[:,:,1]*=-1
other[:,12:48]=v.view('u1').reshape(-1,36)
other[:,7]^=128
b=np.concatenate([np.delete(a,i,axis=0),half,other])
j=np.arange(len(a)-len(i),len(b))
def u(v):
 return np.unique(v.reshape(-1,3).copy().view('V12'))
for p,q in [(a,b),(b,a)]:
 v=np.setdiff1d(u(pts(p)),u(pts(q)),assume_unique=True).view('<f4').reshape(-1,3)
 x,y,z=v.T
 print('Vertex delta',len(v),v.min(0),v.max(0),'minimum absolute Y',abs(y).min())
 assert x.min()>32 and x.max()<90 and abs(y).min()>30.12 and z.max()<35.7
 w=v.copy();w[:,1]*=-1
 assert np.array_equal(u(v),u(w))
print('Exact XZ reflection for both vertex deltas')
for v in (pts(a[i]),pts(b[j])):
 x,y,z=v.transpose(2,0,1)
 assert x.min()>30 and x.max()<91 and z.max()<36
 print('Min absolute face vertex Y',abs(y).min())
out=bytes(80)+struct.pack('<I',len(b))+np.delete(a,i,axis=0).tobytes()+b[j].tobytes()
path=Path('out/V131-shell.stl')
path.write_bytes(out)
print('Final SHA256',hashlib.sha256(out).hexdigest())
mesh=t.load(path)
assert mesh.is_volume and mesh.body_count==1 and mesh.area_faces.min()>0
print('Single watertight solid',len(mesh.faces),'triangles')
s=solid(mesh)
assert abs((s^solid(t.load('out/V124-chassis.stl'))).volume())<.0001
print('Full V124 fit passed')
for name,x,r,y in [('front',-72.12,13,26),('rear',66.88,15.125,31)]:
 for sign in [-1,1]:
  sweep=md.Manifold.cylinder(17.72,(r+.5)/np.cos(np.pi/360),quality=360).rotate((-90*sign,0,0)).translate((x,sign*(y-.5),r-5))
  vol=abs((sweep^s).volume())
  print(name,sign,'0.5 mm padding overlap mm^3',vol)
  assert vol<.0001
data=lzma.compress(struct.pack('<I',len(i))+i.astype('<u4').tobytes()+b[j].tobytes())
for old in Path('tools131').glob('quarter*.xzpart'):old.unlink()
for k in range(0,len(data),185000):
 Path('tools131/quarter%02d.xzpart'%(k//185000)).write_bytes(data[k:k+185000])
