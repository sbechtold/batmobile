import numpy as np,lzma,hashlib
from pathlib import Path
def read(ver):
 return np.fromfile(f'out/V{ver}-shell.stl',dtype='u1',offset=84).reshape(-1,50)
old,new=read(125),read(127)
def points(m):
 return m[:,12:48].copy().view('<f4').reshape(-1,3,3)
p,q=points(old),points(new)
diff=np.any(p!=q,axis=2)
for name,mask in [("fin roots and outboard",abs(p[:,:,1])>=22.5),("vent banks",(p[:,:,0]>=61)&(p[:,:,0]<=75.5)&(abs(p[:,:,1])<=15.4)),("bottom",p[:,:,2]<=11.65)]:
 if name.startswith("fin"):mask=mask.any(1)
 if name.startswith("fin"):assert np.array_equal(old[mask],new[mask])
 print(name,mask.sum(),"unchanged")
 assert np.array_equal(p[mask],q[mask])
for a in (p,q):
 v=a[diff]
 print('Changed bounds',v.min(0),v.max(0))
 assert (v[:,2]>11.65).all() and (abs(v[:,1])<22.5).all()
previous=read(126)
locked=(abs(p[:,:,1])>=22.5).any(axis=1)
assert np.array_equal(previous[locked],new[locked])
print("V126 fin records identical",locked.sum())
ids=np.flatnonzero(np.any(old!=new,axis=1))
patch=lzma.compress(ids.astype('<u4').tobytes()+new[ids].tobytes())
print('Changed faces',len(ids),'patch bytes',len(patch))
Path('tools127/deck.xz').write_bytes(patch)
old[ids]=new[ids]
print('Remaining differences',np.any(old!=new,axis=1).sum())
assert np.array_equal(old,new)
import manifold3d as md,trimesh as t
def solid(name):
 m=t.load('out/'+name+'.stl')
 o=md.Manifold(md.Mesh64(np.asarray(m.vertices),np.array(m.faces,dtype='uint64')))
 assert o.status()==md.Error.NoError
 return o
s=solid('V127-shell')
for name in ['V124-chassis','V123-hatch','V113-box']:
 b=solid(name)
 if name=='V113-box':b=b.translate((-28.25,0,-27.9)).rotate((180,0,0)).translate((0,0,-5))
 print(name,'overlap', (b^s).volume())
 assert abs((b^s).volume())<.0001
