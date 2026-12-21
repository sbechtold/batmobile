import bpy,bmesh,sys,numpy as np
from pathlib import Path
from scipy.spatial import cKDTree
P=Path(sys.argv[-1]).resolve()
shell=bpy.data.objects['Circle_Circle.002']
rib=bpy.data.objects['V78 swept ribs']
def audit(o):
 b=bmesh.new();b.from_mesh(o.data)
 print('audit',len(b.verts),len(b.faces),sum(not e.is_manifold for e in b.edges),sum(not e.is_contiguous for e in b.edges),sum(not e.is_manifold and e.verts[0].co.x>65 and e.verts[0].co.y>29 and e.verts[0].co.z>25 for e in b.edges),flush=True)
 b.free()
bpy.context.view_layer.objects.active=shell
bpy.ops.object.shape_key_remove(all=True,apply_mix=True)
rib.modifiers.clear()
# Tuck the buried end of the relief above the inner wheel return before union.
r=np.array([p.co[:] for p in rib.data.vertices])
u=np.clip((85-r[:,0])/7,0,1)
r[:,2]+=u*u*(3-2*u)*.78*np.maximum(39-r[:,2],0)
rib.data.vertices.foreach_set("co",r.astype("f").ravel())
rib.data.update()
audit(shell)
mirror=shell.modifiers[0]
shell.modifiers.clear()
bo=shell.modifiers.new('Union','BOOLEAN')
bo.operation='UNION'
bo.solver='FAST'
bo.double_threshold=1e-6
bo.object=rib
bpy.ops.object.modifier_apply(modifier=bo.name)
audit(shell)
bpy.data.objects.remove(rib,do_unlink=True)
m=shell.data
def coords(m):
 a=np.empty((len(m.vertices),3),'f')
 m.vertices.foreach_get('co',a.ravel())
 return a.astype(float)
v=coords(m)
print(v.max(0))
# Area-weighted local surface averages on a regular grid to avoid bias
# from the large difference in sampling density between shell and ribs.
from scipy.ndimage import gaussian_filter,map_coordinates
def ease(t):
 t=np.clip(t,0,1)
 return t**3*(10-15*t+6*t*t)
m.calc_loop_triangles()
f=np.array([t.vertices[:] for t in m.loop_triangles])
x,y,z=v.T
zone=(x>56)&(x<111)&(y>23)&(z>19)
f=f[np.all(zone[f],axis=1)]
idx=np.flatnonzero(zone)
p=v[idx]
X,Y,Z=p.T
h=np.interp(X,[55,65,75,85,94,100,106,110],[40,44,47.5,51,54,55,55.3,54.8])
depth=h-Z
# Root fade rolls progressively farther aft with each lower rib.
end=84+.41*np.clip(depth,0,24)
root=ease((X-60)/10)*ease((end+6-X)/14)*ease((Z-25)/6)*ease((depth+1.2)/2.1)*ease((Y-30)/4)*ease((46-Y)/3)*ease((np.hypot(X-66.875,Z-15.125)-17.9)/2.6)
# Exclude the inner wheel barrel and its thin return.
root*=np.maximum(ease((X-80)/5),ease((Z-36)/5))
cap=ease((X-68)/13)*ease((110-X)/4)*ease((Z-50.65)/2.6)*ease((Y-35)/3)*ease((Z-50.85)/1.1)
w=np.maximum(root*ease((Z-29)/4),cap)
step=.38
origin=np.array([55.,22.,18.])
shape=(151,75,105)
def field(v,sigma,normals=False):
 a,b,c=v[f].transpose(1,0,2)
 N=np.cross(b-a,c-a)
 area=np.linalg.norm(N,axis=1)
 mid=(a+b+c)/3
 g=(mid-origin)/step
 keys=np.ravel_multi_index(np.rint(g).astype(int).T,shape,mode='clip')
 q=((v[idx]-origin)/step).T
 def avg(data):
  grid=np.bincount(keys,weights=data,minlength=np.prod(shape)).reshape(shape)
  return map_coordinates(gaussian_filter(grid,sigma/step,mode='constant',truncate=3),q,order=1)
 if normals:
  return unit(np.stack([avg(k) for k in N.T],1))
 return np.stack([avg(k*area) for k in mid.T],1)/np.maximum(avg(area)[:,None],1e-15)
def unit(a):return a/np.maximum(np.linalg.norm(a,axis=1,keepdims=True),1e-12)
before=v.copy()
for sig,amount in [(1.45,.55),(1.05,.45),(.75,.36)]:
 n=field(v,sig,True)
 delta=np.sum((field(v,sig)-v[idx])*n,axis=1)
 v[idx,1]+=w*amount*delta*n[:,1]
 # Keep the projected side coordinates fixed.
m.vertices.foreach_set('co',np.ascontiguousarray(v,dtype='f').ravel())
m.update()
ids=np.empty(len(m.loops),'i')
m.loops.foreach_get('vertex_index',ids)
old=np.empty((len(ids),3),'f')
m.corner_normals.foreach_get('vector',old.ravel())
N=np.zeros_like(v)
N[idx]=field(v,.79,True)
mix=np.zeros(len(v))
mix[idx]=np.maximum(ease(root*1.22),ease(cap*1.6))
a=mix[ids,None]
m.normals_split_custom_set(unit(old*(1-a)+N[ids]*a).tolist())
mod=shell.modifiers.new('XZ symmetry','MIRROR')
mod.use_axis=(False,True,False)
mod.use_bisect_axis=(False,True,False)
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V79-study.blend'),compress=True)
