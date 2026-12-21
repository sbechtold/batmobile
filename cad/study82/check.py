import bpy,numpy as np,bmesh
from pathlib import Path
from mathutils.bvhtree import BVHTree
from scipy.spatial import cKDTree
dg=bpy.context.evaluated_depsgraph_get()
s=bpy.data.objects['Circle_Circle.002']
with bpy.data.libraries.load(str(Path('build/m73/Batmobile-V73-study.blend').resolve())) as (src,dst):
 dst.objects=[s.name]
old=dst.objects[0]
def xyz(data):return np.array([p.co[:] for p in data])
V=xyz(s.data.vertices)
B=xyz(old.data.vertices)
fixed=(B[:,0]<=63)|(B[:,1]<=26)|(B[:,2]<=27.5)
assert np.array_equal(V[fixed],B[fixed])
print("CHECK unchanged outside rear mask",fixed.sum(),"of",len(V))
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
zone=(x>62)&(abs(y)>20)&(z>16)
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
# Find the four successive peaks in the trailing silhouette.
from scipy.signal import find_peaks
Z=np.arange(28,54.8,.15)
profile=np.array([v[(abs(z-h)<.23)&(y>32),0].max(initial=0) for h in Z])
peaks=find_peaks(profile,distance=31,prominence=.6)[0]
print("CHECK trailing peaks XZ",np.c_[profile[peaks],Z[peaks]].round(2).tolist())
assert len(peaks)==4 and np.all(np.diff(profile[peaks])>0)
