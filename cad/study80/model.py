"""Contract the fin section laterally along its original sweep."""
from pathlib import Path
import bpy,sys,numpy as np
P=Path(sys.argv[-1]).resolve()
obj=bpy.data.objects['Circle_Circle.002']
m=obj.data
def ease(t):
 t=np.clip(t,0,1)
 return t*t*(3-2*t)
def lateral(x,y,z):
 # Transition above the wheel and behind the fender into the free blade.
 t=ease((x-73)/27)
 base=36-14*ease((x-84)/19)
 mask=t*ease((z-base)/(13-5.5*ease((x-90)/11)))*ease((y-25)/7)
 line=30.15+.196*(x-45)-.057*(51-z)
 run=113.6-.36*np.maximum(51-z,0)-x
 scale=np.clip(.21+.021*run,.20,.85)
 return y+mask*(1-scale)*(line-y)
p=np.array([a.co[:] for a in m.vertices])
ids=np.empty(len(m.loops),'i')
m.loops.foreach_get('vertex_index',ids)
norm=np.empty((len(ids),3),'f')
m.corner_normals.foreach_get('vector',norm.ravel())
# Inverse transpose of the Y-only deformation, including the smooth falloff.
dx,dy,dz=[((lateral(*(p+e).T)-lateral(*(p-e).T))/.002)[ids] for e in np.eye(3)*.001]
assert dy.min()>0
norm[:,1]/=dy
norm[:,0]-=dx*norm[:,1]
norm[:,2]-=dz*norm[:,1]
norm/=np.maximum(np.linalg.norm(norm,axis=1,keepdims=True),1e-12)
p[:,1]=lateral(*p.T)
m.vertices.foreach_set('co',p.astype('f').ravel())
m.update()
m.normals_split_custom_set(norm.tolist())
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V80-study.blend'),compress=True)
