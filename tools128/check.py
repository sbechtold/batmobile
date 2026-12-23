import numpy as np,lzma,hashlib,trimesh as t,vtk
from pathlib import Path
def read(ver):
 return np.fromfile(f'out/V{ver}-shell.stl',dtype='u1',offset=84).reshape(-1,50)
old,new=read(127),read(128)
def points(m):
 return m[:,12:48].copy().view('<f4').reshape(-1,3,3)
p,q=points(old),points(new)
x,y,z=p.transpose(2,0,1)
y=abs(y)
lock=((y>=24.8)&(x<88))|((y>=22.5)&(x>=88)&(z>=16.3))|(y>=31.8)
assert np.array_equal(old[lock.any(1)],new[lock.any(1)])
print('Frozen records',lock.any(1).sum())
for name,mask in [('vents',(x>=61)&(x<=75.5)&(y<15.4)),('nozzle',(x>=96)&(y<9.7)),('lamps',y>31.8),('floor and outlets',z<8.895)]:
 assert np.array_equal(p[mask],q[mask])
 print(name,'unchanged')
delta=q-p
for name,mask in [('valley',x<61),('crown',(x>75)&(y<9)),('lip',(x>=94)&(y>10))]:
 d=delta[mask][:,2]
 print(name,'Z displacement',d.min(),d.max())
for ver in [127,128]:
 r=vtk.vtkSTLReader();r.SetFileName(f'out/V{ver}-shell.stl');r.Update()
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(r.GetOutput());loc.BuildLocator()
 def top(a,b):
  hit=[0.]*3
  assert loc.IntersectWithLine([a,b,60],[a,b,0],1e-8,vtk.mutable(0.),hit,[0.]*3,vtk.mutable(0),vtk.mutable(0))
  return hit[2]
 profile=np.array([top(i,.017) for i in np.arange(76,95.1,.25)])
 print(ver,'center slope range',np.diff(profile).min()*4,np.diff(profile).max()*4)
 assert np.all(np.diff(profile)<0)
m=t.load('out/V128-shell.stl')
print('volume mesh, bodies, faces, minimum triangle area',m.is_volume,m.body_count,len(m.faces),m.area_faces.min())
assert m.is_volume and m.body_count==1 and len(m.faces)==696000 and m.area_faces.min()>0
print(hashlib.sha256(Path('out/V128-shell.stl').read_bytes()).hexdigest())
ids=np.flatnonzero(np.any(old!=new,axis=1))
patch=lzma.compress(ids.astype('<u4').tobytes()+new[ids].tobytes())
print('Changed faces',len(ids),'patch bytes',len(patch))
Path('tools128/deck.xz').write_bytes(patch)
old[ids]=new[ids]
print('Remaining differences',np.any(old!=new,axis=1).sum())
assert np.array_equal(old,new)
import manifold3d as md,trimesh as t
def solid(name):
 m=t.load('out/'+name+'.stl')
 o=md.Manifold(md.Mesh64(np.asarray(m.vertices),np.array(m.faces,dtype='uint64')))
 assert o.status()==md.Error.NoError
 return o
s=solid('V128-shell')
for name in ['V124-chassis','V123-hatch','V113-box']:
 b=solid(name)
 if name=='V113-box':b=b.translate((-28.25,0,-27.9)).rotate((180,0,0)).translate((0,0,-5))
 print(name,'overlap', (b^s).volume())
 assert abs((b^s).volume())<.0001
