"""Carve the trailing scallops and raise tapered folds in the original V73 skin."""
from pathlib import Path
import bpy,sys,numpy as np
P=Path(sys.argv[-1]).resolve()
m=bpy.data.objects['Circle_Circle.002'].data
def ease(t):
 t=np.clip(t,0,1)
 return t*t*(3-2*t)
def folds(x,y,z):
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
 return X,Y,Z,depth,d
def ends(x,y,z):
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
 return X,Y,Z
# One parabola per ridge, expressed in the final side projection.
arcs=[(53.08,100,.00945),(46.16,95,.0083),(39.97,89,.0105),(34.28,88,.0202)]
def guide(i,x):
 h,c,k=arcs[i]
 return h-k*(x-c)**2
def warp(x,y,z):
 a,b,c,q,d=folds(x,y,z)
 X,Y,Z=ends(a,b,c)
 # Reparameterize the outside of the blade. A crest is an integer q.
 # The crown above q=0 retains its original cut.
 target=guide(0,X)-q*(guide(0,X)-guide(1,X))
 for i in [1,2]:
  target+=np.maximum(0,q-i)*(guide(i-1,X)-2*guide(i,X)+guide(i+1,X))
 weight=ease((x-71-1.5*np.clip(q,0,3))/9)*ease((d+1.45)/2.55)*ease((q+.29)/.27)*ease((3.65-q)/.59)*ease((z-27.5)/3.1)
 weight*=1-ease((X-109)/3)*ease((z-52.72)/.68)
 Z+=weight*(target-Z)
 # Fair plan sweep independently of elevation, using final coordinates.
 return np.stack((X,Y,Z),1)
def fair(x,y,z):
 # Blend by height across the webs, moving both faces near the tips.
 top=-.71*ease((x-104)/7)+.67*ease((x-113.08)/.86)
 high=-.68*ease((x-101)/5.6)+1.06*ease((x-107.77)/1.67)
 mid=-.44*ease((x-97)/5)+1.04*ease((x-102.8)/2.35)
 low=-.55*ease((x-87)/11)*ease((z-28)/4.5)+2.35*ease((x-99.15)/5.9)
 k=low+(mid-low)*ease((z-30.7)/6.5)+(high-mid)*ease((z-38.5)/6)+(top-high)*ease((z-45.8)/5.2)
 gate=ease((y-28)/9)*ease((z-28.52+1.5*ease((x-100.6)/2.75))/2.28)
 Y=y+k*gate*ease((y-32)/7)
 # Both faces converge at the end of each fold.
 for X,Z,C,slope in [(113.7,51.6,45.96,.2),(109.26,44.5,44.45,.22),(104.79,37.3,42.99,.115),(103.91,29.4,41.02,-.31)]:
  f=ease((x-X+3)/2.7)*ease((4-abs(z-Z))/2.8)*gate
  Y+=.16*f*(C+slope*(x-X)-Y)
 return np.stack([x,Y,z],1)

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
a,b,c,q,d=folds(*p.T)
baseline=np.stack(ends(*np.stack([a,b,c],1).astype("f").astype(float).T),1).astype("f")
result=warp(*p.T).astype("f")
result[:,:2]=baseline[:,:2]
result[result[:,2]==ends(a,b,c)[2].astype("f")]=baseline[result[:,2]==ends(a,b,c)[2].astype("f")]
J=np.stack([(fair(*(result+e).T)-fair(*(result-e).T))/.002 for e in .001*np.eye(3)],axis=1)
assert np.linalg.det(J).min()>0
n=np.einsum("ijk,ik->ij",np.linalg.inv(J)[ids],n)
n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-10)
m.vertices.foreach_set("co",fair(*result.astype(float).T).astype("f").ravel())
m.update()
m.normals_split_custom_set(n.tolist())
np.savez(P/"trace.npz",q=q,d=d,x=p[:,0],z=p[:,2],arcs=arcs)
bpy.ops.wm.save_as_mainfile(filepath=str(P/'Batmobile-V85-study.blend'),compress=True)
