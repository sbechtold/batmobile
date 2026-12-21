import bpy,numpy as np,bmesh
from pathlib import Path
from mathutils.bvhtree import BVHTree
from scipy.spatial import cKDTree
dg=bpy.context.evaluated_depsgraph_get()
s=bpy.data.objects['Circle_Circle.002']
with bpy.data.libraries.load(str(Path('build/m78/Batmobile-V78-study.blend').resolve())) as (src,dst):
 dst.objects=[s.name,'V78 swept ribs']
old,rib=dst.objects
def xyz(data):return np.array([p.co[:] for p in data])
V=xyz(s.data.vertices)
B=xyz(old.data.shape_keys.key_blocks['Scallop clearance'].data)
R=xyz(rib.data.vertices)
tips=R[np.arange(38,339,100)*240+120]
assert not cKDTree(V).query(tips)[0].any()
print('CHECK identical V78 tip positions',tips.round(4).tolist())
print('CHECK pitches mm',np.linalg.norm(np.diff(tips,axis=0),axis=1).round(3))
m=s.evaluated_get(dg).data
v=xyz(m.vertices)
assert {tuple(p) for p in v}=={tuple(p) for p in v*[1,-1,1]}
print('CHECK mirrored vertices',len(v))
def borders(o):
 b=bmesh.new();b.from_mesh(o.data)
 return sum(not e.is_manifold for e in b.edges)
print('CHECK raw boundary/nonmanifold edge counts',borders(old),borders(s))
assert borders(old)==borders(s)
m.calc_loop_triangles()
f=np.array([p.vertices[:] for p in m.loop_triangles])
x,y,z=v.T
zone=(x>62)&(y>26)&(z>26)
f=f[np.all(zone[f],axis=1)]
t=BVHTree.FromPolygons(v,f,all_triangles=True)
hits=[(a,b) for a,b in t.overlap(t) if a<b and set(f[a]).isdisjoint(f[b])]
print('CHECK local intersections',len(hits))
for a,b in hits[:8]:print(v[f[a]],v[f[b]])
def profile(p,faces):
 x,y,z=p.T
 edges=faces[:,[0,1,2,0]]
 e=np.stack([edges[:,:3],edges[:,1:]],2).reshape(-1,2)
 a,b=e.T
 ok=(y[a]>26)&(z[a]>24)&(x[a]<x[b])&(x[b]>64)
 a,b=a[ok],b[ok]
 result=[]
 for k in np.arange(65,113.6,.1):
  i=(x[a]<=k)&(x[b]>=k)
  l,r=a[i],b[i]
  result.append(max(z[l]+(z[r]-z[l])*(k-x[l])/(x[r]-x[l]),default=0))
 return np.array(result)
def tris(obj):
 obj.data.calc_loop_triangles()
 return np.array([p.vertices[:] for p in obj.data.loop_triangles])
def both(p,f):return np.maximum(profile(p,f),profile(p,f[:,::-1]))
delta=abs(np.maximum(both(B,tris(old)),both(R,tris(rib)))-both(v,f))
print('CHECK peak Z delta in sampled side view',delta.max(),65+delta.argmax()*.1)
assert delta.max()<.001
assert not hits
# Test the edited fin surfaces directly against the wheels.
for name in ('tire','tire.001'):
 wheel=bpy.data.objects[name]
 print("CHECK upper rear region contacts with",name,len(t.overlap(BVHTree.FromObject(wheel,dg))))
