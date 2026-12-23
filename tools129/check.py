import numpy as np,lzma,hashlib,trimesh as t,vtk
from pathlib import Path
def read(ver):
 return np.fromfile(f'out/V{ver}-shell.stl',dtype='u1',offset=84).reshape(-1,50)
old,new=read(128),read(129)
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
assert np.array_equal(p[:,:,:2],q[:,:,:2])
edited=(p[:,:,2]!=q[:,:,2])
assert np.all((x[edited]>75.6)&(x[edited]<94.6)&(y[edited]<17.5)&(z[edited]>16.3))
assert np.array_equal(points(read(116))[lock],q[lock])
print('V116 fin positions match. All changes restricted to central deck heights.')
curves=[]
for ver in [128,129]:
 r=vtk.vtkSTLReader();r.SetFileName(f'out/V{ver}-shell.stl');r.Update()
 loc=vtk.vtkStaticCellLocator();loc.SetDataSet(r.GetOutput());loc.BuildLocator()
 def top(a,b):
  hit=[0.]*3
  assert loc.IntersectWithLine([a,b,60],[a,b,0],1e-8,vtk.mutable(0.),hit,[0.]*3,vtk.mutable(0),vtk.mutable(0))
  return hit[2]
 xs=np.arange(76,94.51,.25)
 profiles=np.array([[top(i,j+.013) for i in xs] for j in np.arange(-17,17.1,.5)])
 slopes=np.diff(profiles,axis=1)*4
 print(ver,'69 longitudinal sections, slope range',slopes.min(),slopes.max())
 curves.append(profiles[57])
 print(ver,'slope range at Y11.5',slopes[57].min(),slopes[57].max())
 if ver==129:assert slopes.max()<0
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(8.6,4.8))
for curve,label,color in zip(curves,['V128','V129'],['#a34d15','#09666d']):
 ax.plot(xs-xs[0],curve,color=color,lw=2.7,label=label)
k=np.argmax(curves[0]-curves[1])
ax.annotate('',(xs[k]-76,curves[0][k]),(xs[k]-76,curves[1][k]),arrowprops=dict(arrowstyle='<->',color='#243644'))
ax.text(xs[k]-75.6,curves[0][k]+.48,f'{curves[0][k]-curves[1][k]:.2f} mm lower',fontsize=11)
ax.set_title('Deck profile  •  11.5 mm from the centerline',loc='left',pad=16,weight='bold',size=15)
ax.set_ylabel('Height above shell base (mm)')
ax.set_xlabel('Distance from just behind the vents toward the afterburner (mm)')
ax.spines[['right','top']].set_visible(False)
ax.grid(alpha=.14)
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig('out/V129-profile.png',dpi=160)
m=t.load('out/V129-shell.stl')
print('volume mesh, bodies, faces, minimum triangle area',m.is_volume,m.body_count,len(m.faces),m.area_faces.min())
assert m.is_volume and m.body_count==1 and len(m.faces)==696000 and m.area_faces.min()>0
print(hashlib.sha256(Path('out/V129-shell.stl').read_bytes()).hexdigest())
ids=np.flatnonzero(np.any(old!=new,axis=1))
patch=lzma.compress(ids.astype('<u4').tobytes()+new[ids].tobytes())
print('Changed faces',len(ids),'patch bytes',len(patch))
Path('tools129/deck.xz').write_bytes(patch)
old[ids]=new[ids]
print('Remaining differences',np.any(old!=new,axis=1).sum())
assert np.array_equal(old,new)
import manifold3d as md,trimesh as t
def solid(name):
 m=t.load('out/'+name+'.stl')
 o=md.Manifold(md.Mesh64(np.asarray(m.vertices),np.array(m.faces,dtype='uint64')))
 assert o.status()==md.Error.NoError
 return o
s=solid('V129-shell')
for name in ['V124-chassis','V123-hatch','V113-box']:
 b=solid(name)
 if name=='V113-box':b=b.translate((-28.25,0,-27.9)).rotate((180,0,0)).translate((0,0,-5))
 print(name,'overlap', (b^s).volume())
 assert abs((b^s).volume())<.0001
