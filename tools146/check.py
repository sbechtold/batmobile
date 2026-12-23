from records import *
from body import solid,md
import lzma,hashlib,struct,trimesh as t
a,b,i,j=compare()
b=b.copy()
def mirror(h):
 h=h.copy()
 w=pts(h)[:,[0,2,1]].copy()
 w[:,:,1]*=-1
 h[:,12:48]=w.view('u1').reshape(-1,36)
 h[:,7]^=128
 return h
# Take the positive-Y changed surface and reflect only that patch onto V145.
ip=i[pts(a[i])[:,0,1]>0]
half=b[j][pts(b[j])[:,0,1]>0].copy()
_,ix,iy=np.intersect1d(key(a),key(mirror(a[ip])),return_indices=True,assume_unique=True)
assert len(ix)==len(ip)
i=np.sort(np.r_[ip,ix])
b=np.concatenate([np.delete(a,i,axis=0),half,mirror(half)])
j=np.arange(len(b)-2*len(half),len(b))
assert np.array_equal(np.sort(key(a[i])),np.sort(key(mirror(a[i]))))
assert np.array_equal(np.sort(key(b[j])),np.sort(key(mirror(b[j]))))
print('Exact XZ triangle reflection for the whole revised patch',len(half),'faces per side')
def u(v):
 return np.unique(v.reshape(-1,3).copy().view('V12'))
for p,q in [(a,b),(b,a)]:
 v=np.setdiff1d(u(pts(p)),u(pts(q)),assume_unique=True).view('<f4').reshape(-1,3)
 x,y,z=v.T
 print('Vertex delta',len(v),v.min(0),v.max(0),'minimum absolute Y',abs(y).min())
 assert x.min()>23 and x.max()<45.5 and abs(y).min()>28 and abs(y).max()<34 and z.max()<39 and z.min()>29
 w=v.copy();w[:,1]*=-1
 assert np.array_equal(u(v),u(w))
print('Exact XZ reflection for both vertex deltas')
for v in (pts(a[i]),pts(b[j])):
 x,y,z=v.transpose(2,0,1)
 assert x.min()>21 and x.max()<47 and abs(y).min()>27 and z.max()<40 and z.min()>28
 print('Min absolute face vertex Y',abs(y).min())
out=bytes(80)+struct.pack('<I',len(b))+np.delete(a,i,axis=0).tobytes()+b[j].tobytes()
path=Path('out/V146-shell.stl')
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
for old in Path('tools146').glob('quarter*.xzpart'):old.unlink()
for k in range(0,len(data),185000):
 Path('tools146/quarter%02d.xzpart'%(k//185000)).write_bytes(data[k:k+185000])
