"""Carve the trailing scallops and raise tapered folds in the original V73 skin."""
from pathlib import Path
import bpy,sys,numpy as np
P=Path(sys.argv[-1]).resolve()
m=bpy.data.objects['Circle_Circle.002'].data
def ease(t):
 t=np.clip(t,0,1)
 return t*t*(3-2*t)
def warp(x,y,z):
 # Station along the ridge, then depth of the web.
 edge=102+.29*(z-26)+.0039*(z-26)**2
 t=x-edge
 h=55.34-.0089*(x-100)**2
 line=41+.182*(x-100)-.11*(54-z)
 d=y-line
 mask=ease((y-26)/6)*ease((z-27.5)/3.2)
 D=(52.7-z)/7.25
 dist=np.abs(D-np.clip(np.rint(D),0,3))
 crest=(np.maximum(0,1-np.sqrt(dist**2+.0012)/.57))**1.75
 rear=ease((t+16)/16)*mask*ease((D+.33)/.32)*ease((3.88-D)/.8)
 X=x+rear*(3.95*crest-2.5)+ease((t+19)/19)*mask*(.86-3.55*ease((54-z)/24))*ease((z-27.5)/8)
 # Follow the top line on both faces and shorten successive folds.
 depth=(h-2.65-z)/np.maximum(3.2,7.25+(.078+.034*np.tanh(d/2))*(x-101))
 depth+=ease((t+8)/8)*(D-depth)
 sep=np.abs(depth-np.clip(np.rint(depth),0,3))
 relief=np.maximum(0,1-np.sqrt(sep**2+.00078)/.68)**2.2
 root=63+4.85*np.clip(depth,0,3)
 f=ease((x-root)/19)*mask*ease((depth+.40)/.36)*ease((3.85-depth)/.68)
 f*=1-.36*ease((depth-2)/.9)*ease((-d)/2)*(1-ease((x-87)/13))
 out=np.tanh((d+.35)/1.42)
 Y=y+f*(out*(2.06*relief-.48)+ease((t+9)/9)*(.58+.93*crest))
 # Return the inner ridge around the trailing edge to its point.
 Z=z+mask*ease((x-78)/16)*ease((z-28)/9)*(.45-(1.24+.39*ease((z-43)/8)-.60*out*(1-ease((z-43)/8)))*ease((t+12)/12))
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
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V82-study.blend'),compress=True)
