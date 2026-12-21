from pathlib import Path
import bpy,sys,numpy as np
P=Path(sys.argv[-1]).resolve()
m=bpy.data.objects['Circle_Circle.002'].data
def ease(t):
 t=np.clip(t,0,1)
 return t*t*(3-2*t)
def warp(x,y,z):
 # Keep the two intermediate ridges fixed. Taper the bottom fold
 # toward a common tip while drawing its underside into the fender.
 a=ease((x-80)/11)*ease((y-29)/5)*ease((35.9-z)/3.1)*ease((z-27.95)/2.68)
 s=ease((x-87)/16)
 point=ease((x-99.5)/3.9)
 X=x+a*ease((x-92)/9)*(.72*point-.21*ease((30.65-z)/2.55))
 Y=y+a*(1.35*s-.77*point*(y-38.1))
 Z=z+a*(1.12*ease((x-81)/7)-2.43*((np.maximum(x-84,0)/19)**1.97))
 # Replace the rounded end of the crown by a short angled cut.
 cap=ease((z-48)/3.45)*ease((y-36)/4)
 lift=.019*np.maximum(0,x-103)**2+.108*np.maximum(0,x-103)
 lift-=.99*np.maximum(x-110.97,0)
 Z+=cap*lift
 X-=.54*ease((x-106)/6)*ease((y-36)/4)*np.maximum(z-51.6,0)
 return np.stack((X,Y,Z),1)
p=np.array([a.co[:] for a in m.vertices])
ids=np.empty(len(m.loops),'i')
m.loops.foreach_get('vertex_index',ids)
norm=np.empty((len(ids),3),'f')
m.corner_normals.foreach_get('vector',norm.ravel())
J=np.stack([(warp(*(p+e).T)-warp(*(p-e).T))/.002 for e in .001*np.eye(3)],axis=1)
assert np.linalg.det(J).min()>0
print("Jacobian",np.linalg.det(J).min())
n=np.einsum('ijk,ik->ij',np.linalg.inv(J)[ids],norm)
n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-10)
m.vertices.foreach_set('co',warp(*p.T).astype('f').ravel())
m.update()
m.normals_split_custom_set(n.tolist())
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V83-study.blend'),compress=True)
