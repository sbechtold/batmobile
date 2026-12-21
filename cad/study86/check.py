import bpy,numpy as np,bmesh
from pathlib import Path
from mathutils.bvhtree import BVHTree
from scipy.spatial import cKDTree
dg=bpy.context.evaluated_depsgraph_get()
s=bpy.data.objects['Circle_Circle.002']
with bpy.data.libraries.load(str(Path('build/m85/Batmobile-V85-study.blend').resolve())) as (src,dst):
 dst.objects=[s.name]
old=dst.objects[0]
def xyz(data):return np.array([p.co[:] for p in data])
V=xyz(s.data.vertices)
B=xyz(old.data.vertices)
fixed=(np.hypot(B[:,0]-66.875,B[:,2]-15.125)>=23.8)|(B[:,1]<=38)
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
zone=(x>41)&(x<93)&(abs(y)>34)
f=f[np.all(zone[f],axis=1)]
t=BVHTree.FromPolygons(v,f,all_triangles=True)
hits=[(a,b) for a,b in t.overlap(t) if a<b and set(f[a]).isdisjoint(f[b])]
print('CHECK local intersections',len(hits))
prior=v.copy()
from scipy.spatial import cKDTree
d,i=cKDTree(V).query(v*np.array([1,0,1])+abs(v)*[0,1,0]) # rear region has positive X and Z
sel=zone
assert d[sel].max()<1e-5
prior[sel]=B[i[sel]]*[1,1,1]
prior[sel,1]*=np.sign(v[sel,1])
tp=BVHTree.FromPolygons(prior,f,all_triangles=True)
h0={(a,b) for a,b in tp.overlap(tp) if a<b and set(f[a]).isdisjoint(f[b])}
print("CHECK prior intersections and new pairs",len(h0),len(set(hits)-h0))
assert set(hits)<=h0
# Test the outer arch surfaces directly against the wheels.
for name in ('tire','tire.001'):
 wheel=bpy.data.objects[name]
 hits=t.overlap(BVHTree.FromObject(wheel,dg))
 print("CHECK outer tire intersections",name,len(hits))
 assert not hits
old.data.calc_loop_triangles()
t0=BVHTree.FromPolygons(B,[tuple(p.vertices) for p in old.data.loop_triangles],all_triangles=True)
def sample(tree):
 gaps=[]
 for yy in np.linspace(38,46,17):
  for a in np.linspace(-np.pi/2,np.pi/2,181):
   d=tree.ray_cast((66.875,yy,15.125),(np.sin(a),0,np.cos(a)),26)[3]
   gaps.append((d if d is not None else 26)-15.125)
 return np.array(gaps).reshape(17,-1)
a,b=sample(t0),sample(t)
print("CHECK min upper radial gap at y=38..46",a.min(),b.min())
print("CHECK crown gap y=46",a[-1,90],b[-1,90])
print("CHECK worst gap change",np.min(b-a))
assert b.min()>=a.min()-.001 and b.min()>0
