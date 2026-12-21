"""Re-form the inboard web from the V79 joined surface."""
from pathlib import Path
import bpy,sys,numpy as np
P=Path(sys.argv[-1]).resolve()
m=bpy.data.objects['Circle_Circle.002'].data
def ease(t):
 t=np.clip(t,0,1)
 return t*t*(3-2*t)
def warp(x,y,z):
 # The inside face spans from the deck saddle to the rear corner.
 # Pull its leading side forward along the blade. Let the rear crease
 # cross it diagonally and turn down to the outer apex.
 h=39-19*ease((x-76)/25)
 w=ease((x-72)/23)*ease((z-h)/10)*ease((y-30)/6)*ease((z-29)/6)
 line=30.15+.196*(x-45)-.064*(51-z)
 d=y-line
 inner=ease((3.6-d)/10)
 aft=ease((x-82)/20)
 X=x-w*(4.9*inner+.8)*aft
 Y=y-w*(3.2*inner**1.55+.70*d*ease((x-92)/21)) + w*1.18
 Z=z+w*(2.6-3.5*((d+3.4)/7.3)**2)*ease((x-80)/17)*ease((55-z)/6)*ease((y-29)/6)
 # Bow the crown and lower creases across the inner face.
 Z+=ease((x-90)/13)*ease((z-29)/5)*ease((y-30)/4)*(1.75*np.exp(-((y-38.6)/4.5)**2)-.65*np.exp(-((y-33)/2.9)**2))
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
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V81-study.blend'),compress=True)
