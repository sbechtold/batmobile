import bpy,numpy as np,bmesh
from pathlib import Path
from mathutils.bvhtree import BVHTree
from scipy.spatial import cKDTree
dg=bpy.context.evaluated_depsgraph_get()
s=bpy.data.objects['Circle_Circle.002']
with bpy.data.libraries.load(str(Path('build/m79/Batmobile-V79-study.blend').resolve())) as (src,dst):
 dst.objects=[s.name]
old=dst.objects[0]
def xyz(data):return np.array([p.co[:] for p in data])
V=xyz(s.data.vertices)
B=xyz(old.data.vertices)
assert np.array_equal(B[:,[0,2]],V[:,[0,2]])
assert np.array_equal(V[B[:,2]<=22],B[B[:,2]<=22])
print('CHECK identical X and Z for all original vertices',len(V))
i=cKDTree(B).query([[113.6,47.434,50.856],[108.67,46.587,43.636],[104.58,45.24,35.891],[101.33,44.023,28.228]])[1]
print('CHECK apex coordinates',V[i].round(3).tolist())
assert np.all(np.diff(V[i,1])<0)
print("CHECK side pitches",np.linalg.norm(np.diff(V[i][:,[0,2]],axis=0),axis=1).round(3))
for j in i:
 a=(abs(B[:,2]-B[j,2])<2.2)&(B[:,0]>B[j,0]-2)&(B[:,1]>27)
 print('CHECK span within 2 mm of point, old and new',np.ptp(B[a,1]),np.ptp(V[a,1]))
 assert np.ptp(V[a,1])<np.ptp(B[a,1])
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
assert not hits
# Test the edited fin surfaces directly against the wheels.
for name in ('tire','tire.001'):
 wheel=bpy.data.objects[name]
 print("CHECK upper rear region contacts with",name,len(t.overlap(BVHTree.FromObject(wheel,dg))))
