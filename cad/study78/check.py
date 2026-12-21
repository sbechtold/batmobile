from pathlib import Path
import bpy,bmesh,numpy as np
from mathutils.bvhtree import BVHTree
dg=bpy.context.evaluated_depsgraph_get()
def tree(o):return BVHTree.FromObject(o,dg)
shell=bpy.data.objects['Circle_Circle.002']
shelltree=tree(shell)
o=bpy.data.objects['V78 swept ribs']
bm=bmesh.new()
bm.from_mesh(o.data)
assert all(e.is_manifold and e.is_contiguous for e in bm.edges)
assert bm.calc_volume(signed=True)>0
bm.free()
m=o.evaluated_get(dg).data
v=np.array([p.co[:] for p in m.vertices])
assert {tuple(p) for p in v}=={tuple(p) for p in v*[1,-1,1]}
m.calc_loop_triangles()
faces=np.array([f.vertices[:] for f in m.loop_triangles])
t=BVHTree.FromPolygons(v,faces,all_triangles=True)
hits=[(a,b) for a,b in t.overlap(t) if a<b and set(faces[a]).isdisjoint(faces[b])]
print('CHECK self hits',len(hits),'shell contacts',len(t.overlap(shelltree)))
if hits:print(v[faces[hits[0][0]]])
assert not hits and t.overlap(shelltree)
assert all(not t.overlap(tree(bpy.data.objects[n])) for n in ('tire','tire.001'))
with bpy.data.libraries.load(str(Path('build/m73/Batmobile-V73-study.blend').resolve())) as (src,dst):
 dst.objects=[shell.name]
for attr,key,kind,count in [('vertices','co','f',3),('loops','vertex_index','i',1)]:
 def read(m):
  a=getattr(m,attr)
  v=np.empty(len(a)*count,kind)
  a.foreach_get(key,v)
  return v
 assert np.array_equal(read(shell.data),read(dst.objects[0].data))
 print('CHECK V73 identical',attr)
# Count isolated local maxima of longitudinal reach on the unmirrored relief.
pts=np.array([p.co[:] for p in o.data.vertices])
edges=np.array([e.vertices[:] for e in o.data.edges])
peak=np.ones(len(pts),bool)
for a,b in (edges.T,edges[:,::-1].T):
 peak[a[pts[a,0]<=pts[b,0]]]=False
candidates=pts[peak & (pts[:,0]>100)]
visible=[]
for x,y,z in candidates:
 hit=shelltree.ray_cast((130,y,z),(-1,0,0))[0]
 print("CHECK apex X and backing shell X",x,hit.x if hit else None)
 if hit is None or x>hit.x:visible.append([x,y,z])
tips=np.array(visible)
print('CHECK rearward maxima XYZ',tips.round(3).tolist())
assert len(tips)==4
for pt in tips:
 group=pts[(abs(pts[:,2]-pt[2])<2.77)&(pts[:,0]>pt[0]-.5)]
 print('CHECK lateral span in final 0.5 mm',np.ptp(group[:,1]))
key=shell.data.shape_keys.key_blocks['Scallop clearance']
base=np.array([p.co[:] for p in shell.data.vertices])
after=np.array([p.co[:] for p in key.data])
x,y,z=base.T
mask=(x>85)&(abs(y)>29)&(z>21)&(z<59)
assert np.array_equal(base[~mask],after[~mask])
assert np.array_equal(base[:,1],after[:,1])
assert np.all(np.diff(tips,axis=0)<0)
print("CHECK Trailing web, max vertical recess mm",round(float(max(z-after[:,2])),3))
print("CHECK longitudinal, max pullback mm",round(float(max(x-after[:,0])),3))
print('CHECK four successively lower, inboard and forward points per side')
pitch=np.linalg.norm(np.diff(tips,axis=0),axis=1)
print('CHECK distances between successive points in mm',pitch.round(2).tolist())
assert max(pitch)/min(pitch)<1.14
